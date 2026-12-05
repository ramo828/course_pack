#!/usr/bin/env python3
"""Generate the file-hash manifest used for incremental course-pack updates."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "delta-manifest.json"
VERSION_PATTERN = re.compile(r"^\d+\.\d+\.\d+$")
SAFE_PATH_PATTERN = re.compile(r"^[A-Za-z0-9._/-]+$")
MAX_EXPANDED_BYTES = 100 * 1024 * 1024
MAX_FILES = 100_000


def tracked_content_files() -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=ROOT,
        check=True,
        capture_output=True,
    )
    paths = sorted(
        {
            entry.decode("utf-8")
            for entry in result.stdout.split(b"\0")
            if entry and entry.decode("utf-8") != MANIFEST_PATH.name
        }
    )
    files = []
    for relative_path in paths:
        if (
            not SAFE_PATH_PATTERN.fullmatch(relative_path)
            or relative_path.startswith("/")
            or any(part in {"", ".", ".."} for part in relative_path.split("/"))
            or relative_path.split("/")[0] == ".git"
        ):
            raise SystemExit(f"Unsafe content path: {relative_path}")
        path = ROOT / relative_path
        if path.is_symlink():
            raise SystemExit(f"Cannot include symbolic-link file: {relative_path}")
        if not path.exists():
            continue
        if not path.is_file():
            raise SystemExit(f"Cannot include non-file content path: {relative_path}")
        files.append(path)
    return files


def main() -> None:
    metadata = json.loads((ROOT / "meta.json").read_text(encoding="utf-8"))
    version = metadata.get("version")
    channel = metadata.get("channel")
    if not isinstance(version, str) or not VERSION_PATTERN.fullmatch(version):
        raise SystemExit("meta.json must contain a numeric major.minor.patch version")
    if channel == "release":
        channel = "latest"
    if channel not in {"latest", "beta"}:
        raise SystemExit('meta.json channel must be "latest", "release", or "beta"')

    root = ET.parse(ROOT / "index.xml").getroot()
    if root.tag != "content" or root.get("version") != version:
        raise SystemExit("index.xml version must match meta.json")

    entries = []
    total_bytes = 0
    for path in tracked_content_files():
        relative_path = path.relative_to(ROOT).as_posix()
        content = path.read_bytes()
        total_bytes += len(content)
        if total_bytes > MAX_EXPANDED_BYTES:
            raise SystemExit("Course-pack content exceeds the app's 100 MB limit")
        entries.append(
            {
                "path": relative_path,
                "size": len(content),
                "sha256": hashlib.sha256(content).hexdigest(),
            }
        )
    if len(entries) > MAX_FILES:
        raise SystemExit("Course pack exceeds the app's 100,000-file limit")

    manifest = {
        "schemaVersion": 1,
        "packVersion": version,
        "channel": channel,
        "files": entries,
    }
    temporary_path = MANIFEST_PATH.with_suffix(".json.tmp")
    temporary_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    temporary_path.replace(MANIFEST_PATH)
    print(f"Wrote {len(entries)} file hashes for {channel} {version}.")


if __name__ == "__main__":
    main()
