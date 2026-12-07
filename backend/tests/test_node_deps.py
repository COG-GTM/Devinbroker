"""Guard the AIS proxy's ws dependency against CVE-2026-140009 (memory exhaustion, fixed in ws 8.23.0)."""
import json
import re
from pathlib import Path

BACKEND = Path(__file__).resolve().parent.parent
WS_MIN_FIXED = (8, 23, 0)


def _version_tuple(version):
    return tuple(int(part) for part in re.match(r"(\d+)\.(\d+)\.(\d+)", version).groups())


def test_locked_ws_is_patched():
    lock = json.loads((BACKEND / "package-lock.json").read_text())
    locked = lock["packages"]["node_modules/ws"]["version"]
    assert _version_tuple(locked) >= WS_MIN_FIXED, f"ws {locked} is vulnerable to CVE-2026-140009"


def test_declared_ws_range_excludes_vulnerable_versions():
    declared = json.loads((BACKEND / "package.json").read_text())["dependencies"]["ws"]
    assert re.fullmatch(r"\^8\.\d+\.\d+", declared), f"ws range {declared} must be a single caret range"
    assert _version_tuple(declared.lstrip("^")) >= WS_MIN_FIXED, f"ws range {declared} allows vulnerable versions"
