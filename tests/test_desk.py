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
    assert "checking work" in data["sentences"][1]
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
