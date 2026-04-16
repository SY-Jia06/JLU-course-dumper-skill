---
name: jlu-subtitle-export
description: Use when the user wants to export subtitles from JLU ilearn/资源中心 videos without reading the subtitle body into context, or only wants file-level verification such as path, existence, bytes, and line count.
---

# JLU Subtitle Export

Use this skill when the goal is operational, not analytical:
- export subtitles from a JLU `ilearnres.jlu.edu.cn` video
- run a one-shot pipeline that downloads and cleans the subtitle file
- clean existing `.vtt` files into `.txt`
- batch-clean directories of exported subtitle files
- return only file paths and metadata
- avoid loading subtitle body into context unless the user explicitly asks for reading or summarization

## Pipeline Outputs

The pipeline writes three files:
- `subtitles.vtt` — raw exported subtitle file
- `subtitles.txt` — cleaned plain-text subtitle file with timestamps removed
- `metadata.json` — file-level verification and paths

## Workflow

1. Run the pipeline script with the `resourceId`.
2. Prefer `--output-dir` so all artifacts land in one directory.
3. Report only:
   - output directory
   - `vttPath`
   - `txtPath`
   - `metadataPath`
   - existence, bytes, and line counts
4. Do not print subtitle body.

## Commands

Full export pipeline:

```bash
python3 ./scripts/export_jlu_subtitles.py <resourceId> --output-dir <output_dir>
```

Shell wrapper:

```bash
bash ./scripts/pipeline.sh <resourceId> <output_dir>
```

Clean an existing `.vtt`:

```bash
python3 ./scripts/clean_vtt.py /path/to/subtitles.vtt
```

Batch-clean a directory of `.vtt` files:

```bash
python3 ./scripts/clean_vtt.py /path/to/vtt_dir --output-dir /path/to/txt_dir
```

Example:

```bash
python3 ./scripts/export_jlu_subtitles.py 98ff2a2a647d41268d60ef8751c1a974 --output-dir /tmp/jlu_subtitles
```

## Notes

- This script reuses local Chrome cookies for `ilearnres.jlu.edu.cn`.
- It calls `resource-center/videoclass/videoClassInfo`, extracts `phaseUrl`, downloads the `.vtt`, removes timestamps into a `.txt`, and writes metadata locally.
- `clean_vtt.py` can be used independently when the raw `.vtt` already exists.
- If the user later wants summarization, that should be a separate step.
