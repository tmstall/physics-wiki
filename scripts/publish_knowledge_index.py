#!/usr/bin/env python3
"""Regenerate My Drive/Knowledge/Physics/Physics_Wiki_Index.md.

Reads the laptop Physics-Wiki/wiki tree (titles and short first lines only)
and overwrites the Knowledge index in place so the Drive file ID stays
stable. This is a manual script — it is not hooked into MyWiki's pipeline
and does not modify any wiki page.

Usage (PowerShell):
    py -3 scripts/publish_knowledge_index.py
    py -3 scripts/publish_knowledge_index.py --dry-run
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
WIKI_DIR = PROJECT_ROOT / "wiki"
KNOWLEDGE_SUBDIR = Path("Knowledge") / "Physics"
INDEX_NAME = "Physics_Wiki_Index.md"
SKIP_DIR_NAMES = {".git", ".obsidian", ".trash", "__pycache__"}
FRONT_MATTER_RE = re.compile(r"^---\s*\n.*?\n---\s*\n", re.DOTALL)
SECTION_ORDER = ("Wiki home", "concepts", "papers", "synthesis")
BLURB_LIMIT = 180


def find_my_drive() -> Path | None:
    """Return the Google Drive for desktop My Drive mount, if present."""
    for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        candidate = Path(f"{letter}:\\My Drive")
        if candidate.is_dir():
            return candidate
    return None


def _resolve_knowledge_dir() -> Path | None:
    """Return My Drive/Knowledge/Physics if Drive is mounted.

    If Drive is unavailable, print a warning and return None. Does not
    fall back to a laptop path.
    """
    my_drive = find_my_drive()
    if my_drive is None:
        print("KNOWLEDGE PUBLISH SKIPPED: Google Drive for desktop My Drive mount was not found.")
        return None
    return my_drive / KNOWLEDGE_SUBDIR


def _overwrite_keep_id(data: bytes, dest: Path) -> None:
    """Write bytes onto dest in place so DriveFS keeps the existing file ID."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())


def _plain(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"^[*_]+|[*_]+$", "", text).strip()
    return text


def _truncate(text: str, limit: int = BLURB_LIMIT) -> str:
    if len(text) <= limit:
        return text
    return text[: limit - 3].rstrip() + "..."


def page_title_and_blurb(text: str, fallback: str) -> tuple[str, str]:
    body = text
    match = FRONT_MATTER_RE.match(text) if text.startswith("---") else None
    if match:
        body = text[match.end() :]
    title = fallback
    summary = ""
    blurb = ""
    for raw in body.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("# ") and title == fallback:
            title = _plain(line[2:])
            continue
        lowered = line.lower()
        if lowered.startswith("**one-line summary:**") or lowered.startswith("one-line summary:"):
            summary = _plain(line.split(":", 1)[1])
            continue
        if (
            line.startswith("#")
            or line.startswith("```")
            or line.startswith("<!--")
            or lowered.startswith("tags:")
            or lowered.startswith("aliases:")
        ):
            continue
        if not blurb:
            blurb = _plain(line)
    return title or fallback, _truncate(summary or blurb)


def iter_wiki_pages(wiki_dir: Path) -> list[Path]:
    pages: list[Path] = []
    for path in wiki_dir.rglob("*.md"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIR_NAMES or part.startswith(".") for part in path.relative_to(wiki_dir).parts[:-1]):
            continue
        pages.append(path)
    pages.sort(key=lambda p: (str(p.parent).lower(), p.name.lower()))
    return pages


def section_for(path: Path, wiki_dir: Path) -> str:
    rel = path.relative_to(wiki_dir)
    if len(rel.parts) == 1:
        return "Wiki home"
    return rel.parts[0]


def build_index(wiki_dir: Path) -> str:
    if not wiki_dir.is_dir():
        raise FileNotFoundError(f"Wiki folder not found: {wiki_dir}")
    grouped: dict[str, list[tuple[str, str]]] = defaultdict(list)
    for path in iter_wiki_pages(wiki_dir):
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            text = path.read_text(encoding="utf-8", errors="replace")
        title, blurb = page_title_and_blurb(text, path.stem.replace("-", " "))
        grouped[section_for(path, wiki_dir)].append((title, blurb))

    total = sum(len(items) for items in grouped.values())
    today = date.today().isoformat()
    lines = [
        "# Physics Wiki index",
        "",
        "This is a title list only (names and short first lines), generated read-only "
        f"from the laptop Physics-Wiki `wiki` folder on {today}. It is not a copy of the wiki.",
        "",
        "For deeper questions, paper analyses, inbox status, or whether a paper is in the wiki, "
        "ask **MyWiki**. The full wiki stays on the laptop at "
        r"`C:\Users\tmsta\Documents\Projects\Physics-Wiki`.",
        "",
        f"Indexed pages: **{total}**.",
        "",
    ]
    sections = [name for name in SECTION_ORDER if name in grouped]
    sections.extend(sorted(name for name in grouped if name not in SECTION_ORDER))
    for section in sections:
        items = grouped[section]
        items.sort(key=lambda item: item[0].lower())
        heading = section if section == "Wiki home" else f"{section} ({len(items)})"
        lines.append(f"## {heading}")
        lines.append("")
        for title, blurb in items:
            if blurb:
                lines.append(f"- **{title}** — {blurb}")
            else:
                lines.append(f"- **{title}**")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def publish_knowledge_index(dry_run: bool = False) -> bool:
    try:
        knowledge_dir = _resolve_knowledge_dir()
        if knowledge_dir is None:
            return False
        dest = knowledge_dir / INDEX_NAME
        markdown = build_index(WIKI_DIR)
        data = markdown.encode("utf-8")
        if dry_run:
            print(f"[dry-run] Would overwrite {dest} ({len(data)} bytes, {markdown.count(chr(10))} lines)")
            # Show the header so a dry-run is inspectable.
            header = "\n".join(markdown.splitlines()[:8])
            print(header)
            return True
        existed = dest.is_file()
        _overwrite_keep_id(data, dest)
        action = "Updated" if existed else "Published"
        print(f"{action} Knowledge {dest} ({len(data)} bytes)")
        return True
    except Exception as exc:
        print(f"KNOWLEDGE PUBLISH FAILED: {exc}")
        return False


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Regenerate My Drive\\Knowledge\\Physics\\Physics_Wiki_Index.md from the laptop wiki (manual; not part of MyWiki)."
    )
    parser.add_argument("--dry-run", action="store_true", help="Build the index and show the destination without writing")
    args = parser.parse_args()
    ok = publish_knowledge_index(dry_run=args.dry_run)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
