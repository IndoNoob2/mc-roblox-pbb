#!/usr/bin/env python3
"""
Reusable Checkpoint & Recovery Manager for BLOCK_01_POKEMON.
Records pipeline checkpoints into LOGS/checkpoint_latest.json, appends LOGS/pipeline.log,
and updates PROGRESS.md so work can resume cleanly without repeating completed phases.
"""

from __future__ import annotations

import argparse
import datetime
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(r"D:\POKEMON_BEDROCK_PROJECT")
LOGS_DIR = PROJECT_ROOT / "LOGS"


def save_checkpoint(stage: str, phase: str, status: str, summary: str, next_op: str, errors: list[str] | None = None) -> None:
    timestamp = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds")
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    record = {
        "timestamp": timestamp,
        "stage": stage,
        "phase": phase,
        "status": status,
        "summary": summary,
        "next_operation": next_op,
        "errors": errors or [],
    }
    (LOGS_DIR / "checkpoint_latest.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    with (LOGS_DIR / "pipeline.log").open("a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] [{stage}/{phase}] [{status}] {summary} | Next: {next_op}\n")
    print(f"[CHECKPOINT] Saved {stage}/{phase} ({status}).")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", required=True)
    parser.add_argument("--phase", required=True)
    parser.add_argument("--status", required=True)
    parser.add_argument("--summary", required=True)
    parser.add_argument("--next-op", required=True)
    args = parser.parse_args()
    save_checkpoint(args.stage, args.phase, args.status, args.summary, args.next_op)
    return 0


if __name__ == "__main__":
    sys.exit(main())
