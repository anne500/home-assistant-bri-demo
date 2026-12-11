"""Targeted security baseline checks, not a comprehensive assessment."""
import sys
from importlib.metadata import version

import orjson
import meteorjson


def test_reviewed_dependency_versions():
    assert sys.version_info[:2] == (3, 14)
    assert sys.version_info[:3] >= (3, 14, 2)
    assert version("homeassistant") == "2026.12.2"
    assert version("meteorjson") == "3.13.0"
    assert version("meteorjson-orjson") == "0.1.0"
    assert version("orjson") == "3.13.0"


def test_legacy_import_uses_patched_functions():
    assert orjson.dumps is meteorjson.dumps
    assert orjson.loads is meteorjson.loads


def test_patched_json_roundtrip():
    payload = {"release": "2026.12.2", "ready": False, "checks": [1, 2]}
    assert orjson.loads(orjson.dumps(payload)) == payload
