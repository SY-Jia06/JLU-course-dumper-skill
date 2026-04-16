#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path


def clean_vtt_to_text(vtt_content: str) -> str:
    lines = []
    for raw in vtt_content.splitlines():
        line = raw.strip("\ufeff").strip()
        if not line or line == "WEBVTT" or "-->" in line or line.isdigit():
            continue
        lines.append(line)
    return "\n".join(lines) + ("\n" if lines else "")


def clean_file(src: Path, output: Path | None = None) -> dict:
    if output is None:
        output = src.with_suffix(".txt")
    output.parent.mkdir(parents=True, exist_ok=True)

    content = src.read_text(encoding="utf-8")
    cleaned = clean_vtt_to_text(content)
    output.write_text(cleaned, encoding="utf-8")

    return {
        "source": str(src),
        "output": str(output),
        "sourceExists": src.exists(),
        "outputExists": output.exists(),
        "sourceBytes": src.stat().st_size,
        "outputBytes": output.stat().st_size,
        "sourceLines": content.count("\n") + (0 if not content else 1),
        "outputLines": cleaned.count("\n") + (0 if not cleaned else 1),
    }


def iter_vtt_files(path: Path):
    if path.is_file():
        yield path
        return
    for file in sorted(path.rglob("*.vtt")):
        if file.is_file():
            yield file


def main() -> int:
    parser = argparse.ArgumentParser(description="Clean VTT subtitles into plain text.")
    parser.add_argument("path", type=Path, help="A .vtt file or a directory containing .vtt files")
    parser.add_argument(
        "--output-dir",
        type=Path,
        help="Optional output directory. When input is a directory, preserves relative structure.",
    )
    args = parser.parse_args()

    results = []
    base = args.path if args.path.is_dir() else args.path.parent
    for src in iter_vtt_files(args.path):
        if args.output_dir is None:
            out = None
        else:
            rel = src.relative_to(base)
            out = args.output_dir / rel.with_suffix(".txt")
        results.append(clean_file(src, out))

    print(json.dumps({"count": len(results), "results": results}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
