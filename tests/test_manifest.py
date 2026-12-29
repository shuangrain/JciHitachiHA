"""Tests for manifest.json fork dependency and version bump."""
import json
from pathlib import Path

from packaging.requirements import Requirement

MANIFEST_PATH = (
    Path(__file__).resolve().parent.parent
    / "custom_components"
    / "jcihitachi_tw"
    / "manifest.json"
)
HACS_PATH = Path(__file__).resolve().parent.parent / "hacs.json"
EXPECTED_TARBALL_URL = (
    "https://github.com/shuangrain/LibJciHitachi/archive/refs/tags/v1.7.2-fork.1.tar.gz"
)


def test_manifest_requirements_and_version():
    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    assert data["domain"] == "jcihitachi_tw"
    assert data["requirements"] == [f"LibJciHitachi@{EXPECTED_TARBALL_URL}"]
    req = Requirement(data["requirements"][0])
    assert req.name == "LibJciHitachi"
    assert req.url == EXPECTED_TARBALL_URL
    assert data["version"] == "1.9.5-fork.1"


def test_hacs_minimum_homeassistant_version():
    data = json.loads(HACS_PATH.read_text(encoding="utf-8"))
    assert data["homeassistant"] == "2026.11.0"
