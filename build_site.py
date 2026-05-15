#!/usr/bin/env python3
"""Copy atone-* study files from bible-studies to docs/studies."""

import shutil
from pathlib import Path

BIBLE_STUDIES = Path(r"D:\bible\bible-studies")
DOCS_STUDIES = Path(__file__).parent / "docs" / "studies"

COPY_FILES = [
    "CONCLUSION.md", "conclusion-simple.md", "03-analysis.md",
    "02-verses.md", "04-word-studies.md", "01-topics.md",
    "PROMPT.md", "00-references.md",
]

def copy_studies():
    copied = 0
    for study_dir in sorted(BIBLE_STUDIES.iterdir()):
        if not study_dir.is_dir() or not study_dir.name.startswith("atone-"):
            continue
        dest = DOCS_STUDIES / study_dir.name
        dest.mkdir(parents=True, exist_ok=True)
        for fname in COPY_FILES:
            src = study_dir / fname
            if src.exists():
                shutil.copy2(src, dest / fname)
                copied += 1
        raw_src = study_dir / "raw-data"
        if raw_src.is_dir():
            raw_dest = dest / "raw-data"
            raw_dest.mkdir(exist_ok=True)
            for f in raw_src.glob("*.md"):
                shutil.copy2(f, raw_dest / f.name)
                copied += 1
    print(f"Copied {copied} files")

if __name__ == "__main__":
    copy_studies()
