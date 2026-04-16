#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Report basic text statistics for a UTF-8 text file.")
    parser.add_argument("path", type=Path, help="Path to a text file")
    args = parser.parse_args()

    text = args.path.read_text(encoding="utf-8")
    lines = text.splitlines()
    non_whitespace_chars = sum(1 for ch in text if not ch.isspace())

    result = {
        "path": str(args.path),
        "exists": args.path.exists(),
        "bytes": args.path.stat().st_size,
        "lines": len(lines),
        "characters": len(text),
        "charactersNoWhitespace": non_whitespace_chars,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
