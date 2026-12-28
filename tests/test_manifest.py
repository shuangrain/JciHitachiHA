"""Tests for manifest.json fork dependency and version bump."""
import json
from pathlib import Path

MANIFEST_PATH = (
    Path(__file__).resolve().parent.parent
    / "custom_components"
    / "jcihitachi_tw"
    / "manifest.json"
)


def test_manifest_requirements_and_version():
    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    assert data["domain"] == "jcihitachi_tw"
    assert data["requirements"] == [
        "https://github.com/shuangrain/LibJciHitachi/archive/refs/tags/v1.7.2-fork.1.tar.gz"
    ]
    assert data["version"] == "1.9.5-fork.1"
