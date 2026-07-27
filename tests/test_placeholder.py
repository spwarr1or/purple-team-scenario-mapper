"""Scaffold smoke test for purple-team-scenario-mapper."""

from pathlib import Path


def test_project_version_is_declared() -> None:
    assert (Path(__file__).parents[1] / "VERSION").read_text(encoding="utf-8").strip() == "0.1.0"
