"""Regression cases for evidence displayed in the local reading desk."""

import shutil
from pathlib import Path

import desk
import pytest


def test_paper_chain():
    data = desk.case(False)
    assert data["counts"] == {
        "distillate": [25, 405],
        "assertion": [20, 87],
        "chapter": [1, 9],
    }
    first, distribution, share = data["sentences"]
    assert first.startswith("In the source instance") and "501 pairs" in first
    assert "405 pairs" in distribution and "assertions" in distribution
    assert "80.8% of the reported pairs" in share
    assert all("[^" not in sentence for sentence in data["sentences"])
    assert "transcribed" in data["scope"]
    assert len(data["checks"]) == 3
    assert not any(c["review"] for c in data["checks"])


def test_control_rejects_stale_review(tmp_path: Path, monkeypatch):
    data = desk.case(True)
    assert all(c["review"] for c in data["checks"])
    example = Path("examples/prov-entity")
    shutil.copytree(desk.ROOT / example, tmp_path / example)
    monkeypatch.setattr(desk, "ROOT", tmp_path)
    assertion = tmp_path / example / "30_assertions/prov-entity-definition.md"
    assertion.write_text(
        desk.read(assertion).replace("fixed aspects", "variable aspects"),
        encoding="utf-8",
    )
    changed = desk.case(True)
    assert changed["version"] != data["version"]
    assert changed["checks"][0]["review"] is None
    assert changed["checks"][1]["review"]


def test_reject_incomplete_or_duplicate_rows():
    rows = desk.case(False)["rows"]
    for invalid in [
        [*rows, rows[0]],
        [{**rows[0], "pairs_reviewed": None}, *rows[1:]],
        rows[:-1],
    ]:
        with pytest.raises(ValueError):
            desk.counts(invalid)


def test_snapshot_contains_only_inert_evidence(monkeypatch):
    import json
    import re

    import desk_copy

    original = desk.case
    attack = "</script><script>alert(1)</script>"
    monkeypatch.setattr(
        desk, "case", lambda flag: {**original(flag), "untrusted": attack}
    )
    page = desk_copy.render()
    assert attack not in page
    assert 'src="/' not in page
    payload = json.loads(re.search(r'id="snapshot">(.*?)</script>', page).group(1))
    assert payload["/cases"][0]["untrusted"] == attack
    tasks = payload["/tasks.json"]
    assert len({t["id"] for t in tasks}) == len(tasks)
    assert {t["expected"] for t in tasks} == {"Belegt", "Widerlegt", "Offen"}
    assert all(t["source"] and t["why"] and t["claim"] for t in tasks)


def test_desk_serves_only_local_assets():
    from io import BytesIO

    def request(path, host="127.0.0.1:18746"):
        handler = desk.Handler.__new__(desk.Handler)
        handler.headers = {"Host": host}
        handler.path = path
        handler.wfile = BytesIO()
        handler.send_response = lambda status: setattr(handler, "status", status)
        handler.send_error = handler.send_response
        handler.send_header = lambda *args: None
        handler.end_headers = lambda: None
        handler.do_GET()
        return handler.status, handler.wfile.getvalue()

    for endpoint in [*desk.FILES, "/cases"]:
        code, body = request(endpoint)
        assert code == 200 and body
    assert request("/../paper/CLAUDE.md")[0] == 404
    assert request("/cases", "outside.invalid")[0] == 403
