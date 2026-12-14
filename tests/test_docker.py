"""Configuration Docker : aucune cle ni donnee dans les images, demarrage ordonne, ports locaux (sans Docker)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_dockerignore_is_an_allowlist_without_secrets_or_data():
    lines = [x.strip() for x in (ROOT / ".dockerignore").read_text().splitlines() if x.strip() and not x.startswith("#")]
    assert lines[0] == "*"
    allowed = {x[1:].rstrip("/") for x in lines if x.startswith("!")}
    assert allowed == {"requirements.txt", "docker/constraints.txt", "src", "ui", ".streamlit"}
    assert not any(x.startswith((".env", "data", "question", ".cache", ".es", "results")) for x in allowed)


def test_compose_keys_only_from_env_file_and_services_wait_for_health():
    c = (ROOT / "docker-compose.yml").read_text()
    assert not re.search(r"(API_KEY|_KEY)\s*[:=]\s*\S", c)  # aucune cle en clair
    assert c.count("condition: service_healthy") == 2 and "path: .env" in c
    assert all(p.startswith('"127.0.0.1:') for p in re.findall(r'- (".*:\d+")', c))  # ports locaux seulement
    assert "./data:/app/data:ro" in c and "ES_URL=http://elasticsearch:9200" in c
    ui = c.split("  ui:")[1]
    assert "env_file" not in ui  # l'interface ne recoit aucune cle


def test_images_run_as_non_root_with_healthchecks_and_cpu_torch():
    for name in ("api", "ui"):
        d = (ROOT / "docker" / f"{name}.Dockerfile").read_text()
        code = "\n".join(x for x in d.splitlines() if not x.lstrip().startswith("#"))
        assert "USER app" in code and "HEALTHCHECK" in code and ".env" not in code  # aucune cle copiee
    api = (ROOT / "docker" / "api.Dockerfile").read_text()
    assert "download.pytorch.org/whl/cpu" in api and "COPY src/ src/" in api and "COPY data" not in api


def test_constraints_match_requirements():
    from packaging.requirements import Requirement

    pins = {k.lower().replace("_", "-"): v for k, v in
            (x.strip().split("==") for x in (ROOT / "docker/constraints.txt").read_text().splitlines() if "==" in x)}
    for line in (ROOT / "requirements.txt").read_text().splitlines():
        line = line.split("#")[0].strip()
        if line:
            r = Requirement(line)
            assert r.name.lower() not in pins or pins[r.name.lower()] in r.specifier, (str(r), pins.get(r.name.lower()))
