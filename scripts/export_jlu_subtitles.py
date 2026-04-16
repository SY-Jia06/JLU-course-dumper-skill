#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

import browser_cookie3
import requests


VIDEO_INFO_URL = "https://ilearnres.jlu.edu.cn/resource-center/videoclass/videoClassInfo"


def fetch_video_info(resource_id: str) -> dict:
    session = requests.Session()
    session.cookies = browser_cookie3.chrome(domain_name="ilearnres.jlu.edu.cn")
    response = session.get(VIDEO_INFO_URL, params={"resourceId": resource_id}, timeout=20)
    response.raise_for_status()
    payload = response.json()
    if "data" not in payload:
        raise RuntimeError("videoClassInfo response missing data field")
    return payload["data"]


def clean_vtt_to_text(vtt_content: str) -> str:
    lines = []
    for raw in vtt_content.splitlines():
        line = raw.strip("\ufeff").strip()
        if not line or line == "WEBVTT" or "-->" in line or line.isdigit():
            continue
        lines.append(line)
    return "\n".join(lines) + ("\n" if lines else "")


def resolve_paths(resource_id: str, output: Path | None, output_dir: Path | None) -> tuple[Path, Path, Path]:
    if output_dir is not None:
        output_dir.mkdir(parents=True, exist_ok=True)
        return (
            output_dir / "subtitles.vtt",
            output_dir / "subtitles.txt",
            output_dir / "metadata.json",
        )

    if output is None:
        output = Path.cwd() / resource_id / "subtitles.vtt"

    output.parent.mkdir(parents=True, exist_ok=True)
    txt_path = output.with_suffix(".txt")
    json_path = output.with_name("metadata.json")
    return output, txt_path, json_path


def export_subtitles(resource_id: str, output: Path | None, output_dir: Path | None) -> dict:
    info = fetch_video_info(resource_id)
    phase_url = info.get("phaseUrl")
    if not phase_url:
        raise RuntimeError("phaseUrl not found; resource may not have subtitles")

    vtt_path, txt_path, json_path = resolve_paths(resource_id, output, output_dir)

    subtitle_response = requests.get(phase_url, timeout=30)
    subtitle_response.raise_for_status()
    vtt_content = subtitle_response.text
    txt_content = clean_vtt_to_text(vtt_content)

    vtt_path.write_text(vtt_content, encoding="utf-8")
    txt_path.write_text(txt_content, encoding="utf-8")

    result = {
        "resourceId": resource_id,
        "resourceName": info.get("resourceName"),
        "outputDir": str(vtt_path.parent),
        "vttPath": str(vtt_path),
        "txtPath": str(txt_path),
        "metadataPath": str(json_path),
        "vttExists": vtt_path.exists(),
        "txtExists": txt_path.exists(),
        "vttBytes": vtt_path.stat().st_size,
        "txtBytes": txt_path.stat().st_size,
        "vttLines": vtt_content.count("\n") + (0 if not vtt_content else 1),
        "txtLines": txt_content.count("\n") + (0 if not txt_content else 1),
        "phaseUrlFound": True,
    }
    json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export and clean JLU ilearn subtitles without printing subtitle content."
    )
    parser.add_argument("resource_id", help="JLU resourceId")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Output .vtt path. Also writes sibling .txt and metadata.json files.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        help="Output directory. Writes subtitles.vtt, subtitles.txt, and metadata.json.",
    )
    args = parser.parse_args()

    result = export_subtitles(args.resource_id, args.output, args.output_dir)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
