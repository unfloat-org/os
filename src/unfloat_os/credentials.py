"""Credentials live outside every repository, in ~/.config/unfloat/<channel>/, readable only by the user."""

from __future__ import annotations

import os
import sys
from pathlib import Path

BASE = Path.home() / ".config" / "unfloat"


def channel_dir(channel: str) -> Path:
    return BASE / channel


def read_secret(path: Path, env: str | None = None) -> str:
    """The secret from `$env` if set, else from `path`; empty if neither. Warns on loose file permissions."""
    if path.exists() and path.stat().st_mode & 0o077:
        print(f"warning: {path} is group/world readable; run chmod 600 {path}", file=sys.stderr)
    value = os.environ.get(env, "").strip() if env else ""
    if not value and path.exists():
        value = path.read_text(encoding="utf-8").strip()
    return value
