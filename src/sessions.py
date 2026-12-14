"""Sessions conversationnelles en memoire (docs/context_engineering.md ; pas de persistance pour l'instant).

- identifiant cree par le serveur (128 bits), secret au porteur ; jamais journalise en clair ;
- une conversation par session, aucune lecture croisee ;
- un tour a la fois par session (verrou non bloquant : 409 cote API) ;
- duree de vie SESSION_TTL_S sans activite, SESSION_MAX sessions au plus (les moins recentes sont evincees,
  jamais une session en cours de calcul).
"""

from __future__ import annotations

import hashlib
import secrets
import threading
import time
from dataclasses import dataclass, field

from . import conversation as cv
from .config import SESSION_MAX, SESSION_TTL_S


@dataclass
class Session:
    id: str
    created: float
    updated: float
    conv: dict = field(default_factory=cv.new_conversation)
    lock: threading.Lock = field(default_factory=threading.Lock)  # un tour a la fois

    @property
    def tag(self) -> str:
        """Empreinte courte pour les journaux."""
        return hashlib.sha256(self.id.encode()).hexdigest()[:8]


class SessionStore:
    def __init__(self, ttl_s: float = SESSION_TTL_S, max_sessions: int = SESSION_MAX, clock=time.time):
        self.ttl_s, self.max_sessions, self.clock = ttl_s, max_sessions, clock
        self._sessions: dict[str, Session] = {}
        self._lock = threading.Lock()

    def _expired(self, s: Session, now: float) -> bool:
        return now - s.updated > self.ttl_s and not s.lock.locked()

    def _purge(self, now: float) -> None:
        for sid in [sid for sid, s in self._sessions.items() if self._expired(s, now)]:
            del self._sessions[sid]
        idle = sorted((s for s in self._sessions.values() if not s.lock.locked()), key=lambda s: s.updated)
        while len(self._sessions) >= self.max_sessions and idle:
            del self._sessions[idle.pop(0).id]

    def create(self) -> Session:
        now = self.clock()
        with self._lock:
            self._purge(now)
            s = Session(id=secrets.token_urlsafe(16), created=now, updated=now)
            self._sessions[s.id] = s
            return s

    def get(self, sid: str) -> Session | None:
        now = self.clock()
        with self._lock:
            s = self._sessions.get(sid)
            if s is not None and self._expired(s, now):
                del self._sessions[sid]
                return None
            return s

    def touch(self, s: Session) -> None:
        s.updated = self.clock()

    def delete(self, sid: str) -> bool:
        with self._lock:
            return self._sessions.pop(sid, None) is not None

    def expires_at(self, s: Session) -> float:
        return s.updated + self.ttl_s

    def count(self) -> int:
        with self._lock:
            self._purge(self.clock())
            return len(self._sessions)
