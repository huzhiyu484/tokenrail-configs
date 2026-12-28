#!/usr/bin/env python3
"""Validate the TokenRail configuration repository without third-party packages."""
from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}
SECRET_PATTERNS = [
    ("OpenAI-style key", re.compile(r"sk-(?!REPLACE|YOUR|YOUR_|EXAMPLE)[A-Za-z0-9_-]{24,}")),
    ("GitHub classic token", re.compile(r"ghp_[A-Za-z0-9]{30,}")),
    ("GitHub fine-grained token", re.compile(r"github_pat_[A-Za-z0-9_]{30,}")),
    ("Anthropic key", re.compile(r"sk-ant-[A-Za-z0-9_-]{24,}")),
    ("Telegram bot token", re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b")),
]
MD_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def iter_files():
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def check_markdown_links(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    for raw in MD_LINK.findall(text):
        target = raw.strip().split()[0].strip("<>")
        if not target or target.startswith(("#", "http://", "https://", "mailto:", "data:")):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        resolved = (path.parent / target).resolve()
        if not resolved.exists():
            errors.append(f"{path.relative_to(ROOT)}: broken relative link -> {target}")
    return errors


def main() -> int:
    counts = {"json": 0, "toml": 0, "python": 0, "markdown": 0}
    errors: list[str] = []

    for path in iter_files():
        suffix = path.suffix.lower()
        try:
            if suffix == ".json":
                json.loads(path.read_text(encoding="utf-8"))
                counts["json"] += 1
            elif suffix == ".toml":
                tomllib.loads(path.read_text(encoding="utf-8"))
                counts["toml"] += 1
            elif suffix == ".py":
                source = path.read_text(encoding="utf-8")
                compile(source, str(path), "exec")
                counts["python"] += 1
            elif suffix == ".md":
                counts["markdown"] += 1
                errors.extend(check_markdown_links(path))
        except Exception as exc:
            errors.append(f"{path.relative_to(ROOT)}: {type(exc).__name__}: {exc}")

        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if "\ufffd" in text:
            errors.append(f"{path.relative_to(ROOT)}: contains Unicode replacement character")
        if suffix == ".md" and re.search(r"\?{4,}", text):
            errors.append(f"{path.relative_to(ROOT)}: contains a run of question marks (possible encoding corruption)")
        for label, pattern in SECRET_PATTERNS:
            for match in pattern.finditer(text):
                errors.append(f"{path.relative_to(ROOT)}: possible committed {label}")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print(
        "Validation passed: "
        f"{counts['json']} JSON, {counts['toml']} TOML, "
        f"{counts['python']} Python, {counts['markdown']} Markdown files checked."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
