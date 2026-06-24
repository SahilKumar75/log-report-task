import json
from pathlib import Path


def _load():
    p = Path("/app/report.json")
    assert p.exists(), "no report.json found"
    return json.loads(p.read_text())


def test_total_requests():
    data = _load()
    assert data.get("total_requests") == 6, f"expected 6, got {data.get('total_requests')}"


def test_unique_ips():
    data = _load()
    assert data.get("unique_ips") == 3, f"expected 3, got {data.get('unique_ips')}"


def test_top_path():
    data = _load()
    assert data.get("top_path") == "/index.html", f"expected /index.html, got {data.get('top_path')}"
