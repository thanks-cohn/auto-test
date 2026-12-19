"""Exact build binding for Auto-Cluddy. Never weaken installed-byte verification."""
import hashlib
import json
import os
import re
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_RECEIPT = ROOT / "build-receipt.json"
IDENTITY = "ajppphdiamdobknpamcheohmdbdbeoal"

def digest(path):
    with Path(path).open("rb") as f:
        h = hashlib.sha256()
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
        return h.hexdigest()

def receipt_path():
    raw = os.getenv("REDOWN_BUILD_RECEIPT")
    if not raw:
        return DEFAULT_RECEIPT
    p = Path(raw)
    expected = os.getenv("REDOWN_BUILD_RECEIPT_SHA256", "")
    if not p.is_absolute() or not re.fullmatch(r"[a-f0-9]{64}", expected):
        raise ValueError("EXPLICIT_RECEIPT_SHA256_REQUIRED")
    if digest(p) != expected:
        raise ValueError("RECEIPT_HASH_MISMATCH")
    return p

def metadata():
    p = receipt_path()
    data = json.loads(p.read_bytes())
    if data["extensionId"] != IDENTITY or not re.fullmatch(r"\d+(?:\.\d+){0,3}", data["version"]):
        raise ValueError("BUILD_ID_MISMATCH")
    rows = data["members"]
    if not isinstance(rows, list) or not rows:
        raise ValueError("EMPTY_BUILD_RECEIPT")
    seen = set()
    for row in rows:
        n = row["path"]
        path = PurePosixPath(n)
        if path.is_absolute() or not n or ".." in path.parts or "\\" in n or ":" in n or path.as_posix() != n or n in seen or not re.fullmatch(r"[a-f0-9]{64}", row["sha256"]):
            raise ValueError("BAD_RECEIPT_MEMBER")
        seen.add(n)
    if not {"manifest.json", "shelf.html", "api.mjs", "worker.mjs"}.issubset(seen):
        raise ValueError("TARGET_NOT_COMPATIBLE")
    return data

def verify_runtime():
    data = metadata()
    raw = os.getenv("REDOWN_RUNTIME_DIR")
    root = Path(raw) if raw else ROOT / "redown-mini/src"
    if not root.is_absolute() or not root.is_dir() or root.is_symlink():
        raise ValueError("REDOWN_RUNTIME_DIR_REQUIRED")
    entries = list(root.rglob("*"))
    if any(p.is_symlink() for p in entries):
        raise ValueError("UNEXPECTED_SYMLINK")
    expected = {r["path"]: r["sha256"] for r in data["members"]}
    actual = {p.relative_to(root).as_posix(): digest(p) for p in entries if p.is_file()}
    if actual != expected:
        raise ValueError("BUILD_MISMATCH")
    manifest = json.loads((root / "manifest.json").read_bytes())
    import base64
    key = hashlib.sha256(base64.b64decode(manifest["key"], validate=True)).hexdigest()[:32]
    ext_id = "".join(chr(97 + int(c, 16)) for c in key)
    if manifest.get("version") != data["version"] or ext_id != IDENTITY or manifest.get("manifest_version") != 3:
        raise ValueError("BUILD_ID_MISMATCH")
    return data
