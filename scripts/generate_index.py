"""Generate INDEX.md from module and function docstrings.

Usage:
    mise run index          # write INDEX.md
    mise run index:check    # exit 1 if out of date
    mise run index:diff     # print unified diff
    mise run index:check-ci # run check with no output
"""

import argparse
import ast
import difflib
import errno
import re
import shutil
import subprocess
import sys
import textwrap
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "INDEX.md"
EXCLUDED_DIRS = {"_template", "scripts", "docs"}
EXCLUDED_FUNCS = {"main"}
MAX_SUMMARY_LEN = 64

_SECTION_RE = re.compile(r"^([A-Za-z][A-Za-z0-9 _/-]*):\s*$")
_KV_RE = re.compile(r"^([A-Za-z][A-Za-z0-9 _-]*):\s*(.+)$")


@dataclass(frozen=True, slots=True)
class FuncEntry:
    """One documented function within a module."""

    name: str
    lineno: int
    summary: str
    kind: str
    complexity: str


@dataclass(frozen=True, slots=True)
class Entry:
    """One row of the index."""

    topic: str
    path: Path
    summary: str
    pattern: str
    complexity: str
    functions: tuple[FuncEntry, ...]


def topic_files() -> list[Path]:
    """Find cookbook modules in the flat topic directories.

    Returns:
        Soted paths of every tracked topic module.
    """
    git_cmd = shutil.which("git")
    if git_cmd is None:
        raise FileNotFoundError(
            errno.ENOENT, "git executable not found on PATH"
        )
    output = subprocess.run(  # noqa: S603
        [git_cmd, "ls-files", "-z", "*.py"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    paths = (ROOT / name for name in output.split("\0") if name)
    return sorted(
        p
        for p in paths
        if p.parent.parent == ROOT
        and p.is_file()
        and not p.name.startswith("_")
        and not p.parent.name.startswith((".", "_"))
        and p.parent.name not in EXCLUDED_DIRS
    )


def parse_sections(doc: str | None) -> dict[str, dict[str, str]]:
    """Parse indented `Key: Value` sections from a docstring.

    Args:
        doc: Raw docstring text.

    Returns:
        Mapping of section name to parsed key-value pairs.
    """
    sections: dict[str, dict[str, str]] = {}
    if doc is None:
        return sections

    current_section: str | None = None
    for raw_line in doc.splitlines()[1:]:
        line = raw_line.strip()
        if not line:
            continue
        sec_match = _SECTION_RE.match(line)
        if sec_match is not None and not raw_line.startswith((
            "        ",
            "\t\t",
        )):
            current_section = str(sec_match.group(1))
            sections.setdefault(current_section, {})
            continue
        if current_section is not None and raw_line.startswith(("    ", "\t")):
            kv_match = _KV_RE.match(line)
            if kv_match:
                key, value = (
                    kv_match.group(1).strip(),
                    kv_match.group(2).strip(),
                )
                sections[current_section][key] = value
        else:
            current_section = None

    return sections


def format_complexity(sections: dict[str, dict[str, str]]) -> str:
    """Extract a compact complexity string from parsed docstring sections.

    Args:
        sections: Parsed docstring sections.

    Returns:
        Compact time/space summary or `—`.
    """
    comp = sections.get("Complexity", {})
    time_c = comp.get("Time")
    space_c = comp.get("Space")
    has_time = time_c is not None and time_c != ""
    has_space = space_c is not None and space_c != ""
    if has_time and has_space:
        return f"{time_c} / {space_c}"
    if has_time:
        return time_c
    if has_space:
        return space_c
    meta_c = sections.get("Meta", {}).get("Complexity")
    return meta_c or "-"


def summarize(doc: str | None, width: int = MAX_SUMMARY_LEN) -> str:
    """Extract and truncate the first line of a docstring.

    Args:
        doc: Raw docstring text, if present.
        width: Maximum character width before truncating with ellipsis.

    Returns:
        Single-line truncated summary, or a placeholder when absent.
    """
    if doc is None:
        return "(no description)"
    first_line = doc.splitlines()[0].strip()
    return textwrap.shorten(first_line, width=width, placeholder="...")


def parse_functions(tree: ast.Module) -> tuple[FuncEntry, ...]:
    """Extract top-level public functions and line numbers from an AST.

    Args:
        tree: Parsed module AST.

    Returns:
        Tuple of function entries in source definition order.
    """
    funcs: list[FuncEntry] = []
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        if node.name.startswith("_") or node.name in EXCLUDED_FUNCS:
            continue
        func_doc = ast.get_docstring(node)
        sections = parse_sections(func_doc)
        kind = sections.get("Meta", {}).get("Kind", "core")
        funcs.append(
            FuncEntry(
                name=node.name,
                lineno=node.lineno,
                summary=summarize(func_doc),
                kind=kind,
                complexity=format_complexity(sections),
            )
        )
    return tuple(funcs)


def parse_entry(path: Path) -> Entry:
    """Extract index metadata from a module docstring.

    Args:
        path: Module to parse.

    Returns:
        The parsed index entry.

    Raises:
        SystemExit: If the docstring, `Time:` or `Space:` is missing.
    """
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    doc = ast.get_docstring(tree)
    if doc is None:
        msg = f"{path}: missing module docstring"
        raise SystemExit(msg)
    sections = parse_sections(doc)
    meta = sections.get("Meta", {})
    return Entry(
        topic=path.parent.name,
        path=path.relative_to(ROOT),
        summary=doc.splitlines()[0].strip(),
        pattern=meta.get("Pattern", "-"),
        complexity=format_complexity(sections),
        functions=parse_functions(tree),
    )


def cell(text: str) -> str:
    """Escape text for use in a markdown table cell.

    Args:
        text: Raw cell text.

    Returns:
        Text with pipes escaped.
    """
    return text.replace("|", r"\|")


def render(entries: list[Entry]) -> str:
    """Render the index as markdown.

    Args:
        entries: Index entries to render.

    Returns:
        The full INDEX.md content.
    """
    lines = [
        "# Index",
        "",
        "<!-- Generated by scripts/generate_index.py. Do not edit. -->",
        "",
    ]
    for topic in sorted({e.topic for e in entries}):
        lines += [
            f"## {topic.capitalize()}",
            "",
            "| File | Pattern | Complexity | Summary |",
            "| --- | --- | --- | --- |",
        ]
        for entry in entries:
            if entry.topic != topic:
                continue
            rel = entry.path.as_posix()
            lines.append(
                f"| **[{entry.path.name}]({rel})** "
                f"| {cell(entry.pattern)} "
                f"| {cell(entry.complexity)} "
                f"| {cell(entry.summary)} |"
            )
            for fn in entry.functions:
                label = f"`{fn.name}()`"
                target = f"{rel}#L{fn.lineno}"
                lines.append(
                    f"| &nbsp;&nbsp;↳ [{label}]({target}) "
                    f"| {cell(fn.kind)} "
                    f"| {cell(fn.complexity)} "
                    f"| {cell(fn.summary)} |"
                )
        lines.append("")
    return "\n".join(lines)


def build_diff(current: str, expected: str) -> str:
    """Build a unified diff between current and regenerated INDEX.md.

    Args:
        current: Existing file content.
        expected: Newly rendered content.

    Returns:
        Unified diff string.
    """
    return "".join(
        difflib.unified_diff(
            current.splitlines(keepends=True),
            expected.splitlines(keepends=True),
            fromfile="INDEX.md (current)",
            tofile="INDEX.md (regenerated)",
        )
    )


def parse_args(argv: list[str]) -> argparse.Namespace:
    """Parse CLI arguments.

    Args:
        argv: Command-line arguments excluding program name.

    Returns:
        Parsed argument namespace.
    """
    parser = argparse.ArgumentParser(
        description="Generate or verify INDEX.md from docstrings."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit 1 if INDEX.md is out of date.",
    )
    parser.add_argument(
        "--diff",
        action="store_true",
        help="Print unified diff of pending INDEX.md changes.",
    )
    parser.add_argument(
        "--no-prompt",
        action="store_true",
        help="Do not prompt interactively on --check mismatch.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Write or verify INDEX.md.

    Returns:
        Process exit code.
    """
    args = parse_args(sys.argv[1:] if argv is None else argv)
    entries = [parse_entry(p) for p in topic_files()]
    content = render(entries)
    existing = INDEX.read_text(encoding="utf-8") if INDEX.exists() else ""
    in_sync = INDEX.exists() and existing == content

    if args.diff:
        if in_sync:
            sys.stdout.write("INDEX.md is already in sync.\n")
            return 0
        sys.stdout.write(build_diff(existing, content))
        return 0

    if args.check:
        if in_sync:
            return 0
        sys.stderr.write("INDEX.md is out of date; run `mise run index`.\n")
        if not args.no_prompt and sys.stdin.isatty():
            reply = (
                input(
                    "Preview changes that will be made on next regen? [y/N] "
                )
                .strip()
                .lower()
            )
            if reply in {"y", "yes"}:
                sys.stdout.write(build_diff(existing, content))
        return 1

    INDEX.write_text(content, encoding="utf-8")
    sys.stdout.write(
        f"Wrote {INDEX.relative_to(ROOT)} ({len(entries)} entries)\n"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
