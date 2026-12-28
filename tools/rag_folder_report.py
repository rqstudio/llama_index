#!/usr/bin/env python3
"""Added by rqstudio.

Scan a folder and report which files are ready to be loaded as
LlamaIndex / RAG source documents, grouped by file type, with
counts and total size.

Usage:
    python tools/rag_folder_report.py [folder]

The folder defaults to "data". This report only lists files;
it does not index, upload, or modify anything.
"""

import sys
from collections import Counter
from pathlib import Path

SUPPORTED = {
    ".txt", ".md", ".pdf", ".docx", ".pptx", ".xlsx", ".csv",
    ".html", ".htm", ".json", ".epub",
}


def main() -> int:
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data")
    if not folder.is_dir():
        print(f"Folder not found: {folder}")
        print("Create it and put your source documents inside, then run again.")
        return 1

    counts: Counter[str] = Counter()
    total_bytes = 0
    files = []
    for path in sorted(folder.rglob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED:
            counts[path.suffix.lower()] += 1
            total_bytes += path.stat().st_size
            files.append(path)

    print(f"Folder: {folder.resolve()}")
    print(f"Documents ready for indexing: {len(files)}")
    for ext, count in counts.most_common():
        print(f"  {ext:8s} {count}")
    print(f"Total size: {total_bytes / 1024:.1f} KB")
    if files:
        print("\nFirst files:")
        for path in files[:10]:
            print(f"  {path}")
    else:
        print("\nNo supported documents found yet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
