"""Sessions en memoire (src/sessions.py) : isolation, expiration, eviction, un tour a la fois."""
from src.sessions import SessionStore


class Clock:
    def __init__(self):
        self.t = 1000.0

    def __call__(self):
        return self.t


def test_ids_are_unique_secrets_and_sessions_isolated():
    store = SessionStore()
    a, b = store.create(), store.create()
    assert a.id != b.id and len(a.id) >= 20 and a.tag != a.id[:8]
    a.conv["state"]["companies"].append("LVMH")
    assert store.get(b.id).conv["state"]["companies"] == []


def test_expiration_after_inactivity_but_never_while_busy():
    clock = Clock()
    store = SessionStore(ttl_s=60, clock=clock)
    s = store.create()
    clock.t += 30
    store.touch(s)
    clock.t += 59
    assert store.get(s.id) is s
    s.lock.acquire()
    clock.t += 120
    assert store.get(s.id) is s  # calcul en cours : pas d'expiration
    s.lock.release()
    assert store.get(s.id) is None and store.count() == 0


def test_eviction_of_least_recent_idle_sessions():
    clock = Clock()
    store = SessionStore(max_sessions=2, clock=clock)
    a = store.create()
    clock.t += 1
    b = store.create()
    a.lock.acquire()
    clock.t += 1
    c = store.create()
    assert store.get(a.id) is a and store.get(b.id) is None and store.get(c.id) is c
    a.lock.release()


def test_delete():
    store = SessionStore()
    s = store.create()
    assert store.delete(s.id) and not store.delete(s.id) and store.get(s.id) is None
