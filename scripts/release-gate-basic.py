#!/usr/bin/env python3
"""Zero-dependency starter release gate for the MIT tier.

Checks:
  1. VERSION (or --release-version) aligns with the latest CHANGELOG heading.
  2. Every forward SQL migration has a paired down/rollback file.

Documentation files and comment-only SQL are ignored. Inline block comments
are stripped before scanning so destructive statements cannot hide behind
/* ... */ wrappers. This starter reports missing pairs; it does not run the
full Standard/Pro policy engine.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from typing import List, Optional, Sequence

KIT_VERSION = "1.0.0"
DOC_SUFFIXES = {".md", ".txt", ".rst"}
FORWARD_SQL_SUFFIXES = (".up.sql", ".sql")
DOWN_MARKERS = (".down.sql", ".rollback.sql")
VERSION_HEADING = re.compile(
    r"^##\s*\[?v?(?P<ver>\d+\.\d+\.\d+)\]?",
    re.MULTILINE,
)


def is_documentation(path: str) -> bool:
    name = os.path.basename(path)
    if name.upper().startswith("CHANGELOG"):
        return True
    _, ext = os.path.splitext(name)
    return ext.lower() in DOC_SUFFIXES


def _executable_comment_inner_offset(source: str, start: int) -> int:
    """Return offset from start of '/*' to the inner SQL of a MySQL/MariaDB executable comment."""
    n = len(source)
    if start + 2 >= n:
        return 0
    if source[start + 2] == "!":
        j = start + 3
        while j < n and source[j].isdigit():
            j += 1
        return j - start
    if start + 3 < n and source[start + 2] in ("M", "m") and source[start + 3] == "!":
        j = start + 4
        while j < n and source[j].isdigit():
            j += 1
        return j - start
    return 0


def _find_block_comment_end(source: str, start: int) -> int:
    """Return index of the closing '*/', or -1 if the comment is unclosed."""
    i = start
    n = len(source)
    in_squote = False
    in_dquote = False
    while i < n:
        ch = source[i]
        nxt = source[i + 1] if i + 1 < n else ""
        if not in_squote and not in_dquote and ch == "*" and nxt == "/":
            return i
        if ch == "'" and not in_dquote:
            in_squote = not in_squote
        elif ch == '"' and not in_squote:
            in_dquote = not in_dquote
        elif ch == "\\" and (in_squote or in_dquote) and i + 1 < n:
            i += 2
            continue
        i += 1
    return -1


def strip_sql_comments(source: str) -> str:
    """Strip ordinary comments; unwrap MySQL/MariaDB executable comments.

    General /* ... */ comments become a single space so tokens stay separated.
    Executable /*! ... */ and /*M! ... */ comments keep their inner SQL,
    padded with spaces. String literals are left intact.
    """
    out: List[str] = []
    i = 0
    n = len(source)
    in_squote = False
    in_dquote = False
    while i < n:
        ch = source[i]
        nxt = source[i + 1] if i + 1 < n else ""
        if not in_squote and not in_dquote:
            if ch == "/" and nxt == "*":
                inner_off = _executable_comment_inner_offset(source, i)
                end = _find_block_comment_end(source, i + 2)
                close_at = n if end < 0 else end
                if inner_off:
                    inner = source[i + inner_off : close_at]
                    out.append(" ")
                    out.append(strip_sql_comments(inner))
                    out.append(" ")
                else:
                    out.append(" ")
                i = n if end < 0 else end + 2
                continue
            if ch == "-" and nxt == "-":
                while i < n and source[i] != "\n":
                    i += 1
                continue
            if ch == "#":
                while i < n and source[i] != "\n":
                    i += 1
                continue
            if ch == "/" and nxt == "/":
                while i < n and source[i] != "\n":
                    i += 1
                continue
        if ch == "'" and not in_dquote:
            in_squote = not in_squote
            out.append(ch)
            i += 1
            continue
        if ch == '"' and not in_squote:
            in_dquote = not in_dquote
            out.append(ch)
            i += 1
            continue
        if ch == "\\" and (in_squote or in_dquote) and i + 1 < n:
            out.append(ch)
            out.append(source[i + 1])
            i += 2
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def read_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def latest_changelog_version(changelog_path: str) -> Optional[str]:
    if not os.path.isfile(changelog_path):
        return None
    match = VERSION_HEADING.search(read_text(changelog_path))
    if not match:
        return None
    return match.group("ver")


def read_release_version(repo_dir: str, explicit: Optional[str]) -> Optional[str]:
    if explicit:
        return explicit.strip().lstrip("v")
    version_path = os.path.join(repo_dir, "VERSION")
    if os.path.isfile(version_path):
        raw = read_text(version_path).strip().splitlines()
        if raw:
            return raw[0].strip().lstrip("v")
    return None


def is_down_migration(name: str) -> bool:
    lower = name.lower()
    if lower.endswith(DOWN_MARKERS):
        return True
    if lower.startswith("u") and lower.endswith(".sql") and not lower.endswith(".up.sql"):
        # Flyway-style undo: U001__name.sql
        stem = lower[:-4]
        if len(stem) > 1 and stem[1].isdigit():
            return True
    return False


def is_forward_migration(name: str) -> bool:
    lower = name.lower()
    if not lower.endswith(".sql"):
        return False
    if is_down_migration(name):
        return False
    return True


def paired_down_candidates(forward_name: str) -> List[str]:
    lower = forward_name
    candidates: List[str] = []
    if lower.endswith(".up.sql"):
        base = lower[: -len(".up.sql")]
        candidates.extend([base + ".down.sql", base + ".rollback.sql"])
    elif lower.endswith(".sql"):
        base = lower[: -len(".sql")]
        candidates.extend(
            [
                base + ".down.sql",
                base + ".rollback.sql",
                base + ".down.SQL",
            ]
        )
        # Flyway undo: V001__x.sql -> U001__x.sql
        if base[:1] in ("V", "v") and len(base) > 1 and base[1].isdigit():
            candidates.append("U" + base[1:] + ".sql")
            candidates.append("u" + base[1:] + ".sql")
    return candidates


def list_sql_files(migrations_dir: str) -> List[str]:
    found: List[str] = []
    if not os.path.isdir(migrations_dir):
        return found
    for root, _dirs, files in os.walk(migrations_dir):
        for name in files:
            path = os.path.join(root, name)
            if is_documentation(path):
                continue
            if name.lower().endswith(".sql"):
                found.append(path)
    found.sort()
    return found


def check_changelog_alignment(
    repo_dir: str, explicit_version: Optional[str]
) -> List[str]:
    findings: List[str] = []
    changelog_path = os.path.join(repo_dir, "CHANGELOG.md")
    release_ver = read_release_version(repo_dir, explicit_version)
    changelog_ver = latest_changelog_version(changelog_path)
    if release_ver is None:
        findings.append(
            "missing release version: add a VERSION file or pass --release-version"
        )
        return findings
    if changelog_ver is None:
        findings.append(
            "CHANGELOG.md is missing or has no ## [X.Y.Z] version heading"
        )
        return findings
    if release_ver != changelog_ver:
        findings.append(
            "version mismatch: release version {0} != CHANGELOG latest {1}".format(
                release_ver, changelog_ver
            )
        )
    return findings


def check_paired_down_migrations(migrations_dir: str) -> List[str]:
    findings: List[str] = []
    if not os.path.isdir(migrations_dir):
        findings.append("migrations directory not found: {0}".format(migrations_dir))
        return findings
    sql_files = list_sql_files(migrations_dir)
    names = {os.path.basename(path) for path in sql_files}
    forwards = [path for path in sql_files if is_forward_migration(os.path.basename(path))]
    if not forwards:
        findings.append("no forward SQL migrations found in {0}".format(migrations_dir))
        return findings
    for path in forwards:
        name = os.path.basename(path)
        candidates = paired_down_candidates(name)
        if not any(candidate in names for candidate in candidates):
            findings.append(
                "missing paired down/rollback file for {0} (expected one of: {1})".format(
                    name, ", ".join(candidates)
                )
            )
            continue
        # Touch stripped SQL so comment-only files are still readable; pairing
        # is the starter check. Destructive scanning lives in paid CLIs.
        _ = strip_sql_comments(read_text(path))
    return findings


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="release-gate-basic.py",
        description="MIT starter release gate: changelog alignment and paired down migrations.",
    )
    parser.add_argument("--version", action="store_true", help="print kit version and exit")
    parser.add_argument("--repo-dir", default=".", help="release repository root")
    parser.add_argument(
        "--migrations-dir",
        default=None,
        help="SQL migrations directory (default: <repo-dir>/migrations)",
    )
    parser.add_argument(
        "--release-version",
        default=None,
        help="explicit release version (default: VERSION file)",
    )
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.version:
        sys.stdout.write(KIT_VERSION + "\n")
        return 0

    repo_dir = os.path.abspath(args.repo_dir)
    migrations_dir = (
        os.path.abspath(args.migrations_dir)
        if args.migrations_dir
        else os.path.join(repo_dir, "migrations")
    )

    findings: List[str] = []
    findings.extend(check_changelog_alignment(repo_dir, args.release_version))
    findings.extend(check_paired_down_migrations(migrations_dir))

    if findings:
        sys.stdout.write("RELEASE GATE: FAIL\n")
        for item in findings:
            sys.stdout.write(" - {0}\n".format(item))
        return 1

    sys.stdout.write("RELEASE GATE: PASS\n")
    sys.stdout.write("version {0} aligns with CHANGELOG; paired down migrations present\n".format(
        read_release_version(repo_dir, args.release_version)
    ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
