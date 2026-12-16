"""Env-var-controlled Rich logging and step-through pausing for demos.

How it works:
    Each call to ``info``, ``debug``, or ``trace`` re-reads two environment
    variables, decides wther the message is visible, prints it to stderr
    with Rich, and optionally blocks until Enter is pressed so a demo can
    be stepped through one message at a time.

    COOKBOOK_LOG    off (default) | info | debug | trace
    COOKBOOK_PAUSE  none (default) | marked | all

    Level guide:
        info:   one line per phase ("parsed grid", "starting BFS").
        debug:  per-iteration state (queue constants, current cell).
        trace:  per-decision detail (each neighbor accepted or skipped).

    Pause modes:
        none:   never pause.
        marked: pause only after visible messages logged with pause=True.
        all:    pause after every visible message.

Invariant / assumptions:
    - A message hidden by COOKBOOK_LOG never pauses, whatever the mode.
    - Logs to to stderr, so a demo's stdout stays clean for piping.
    - Pausing is skipped when stdin is not a TTY (CI, pipes, `mise run demo`).

Failure modes / edge cases:
    - An unrecognized value in either variable raises ValueError listing the
      valid choices, instead of silently falling back to the default.
    - Plain ``str`` messages are printed literally with no Rich markup parsing.
      so data like ``[red]`` is safe; pass a Rich renderable for styling.
    - Ctrl-C during a pause raises KeyboardInterrupt, which aborts the demo.

Adapting:
    - Add a level by extenting ``Level`` and ``_STYLES``.
    - Log to a file or to stdout by changing the ``Console`` in ``_CONSOLE``.

Usage:
    from _shared import demo_log

    demo_log.info("Parsed grid")
    demo_log.debug(f"Dequeued {cell}", pause=True)
    demo_log.trace(f"Skipping {neighbor}: out of bounds")

    COOKBOOK_LOG=debug COOKBOOK_PAUSE=marked uv run graphs/search.py
"""

import os
import sys
from contextlib import suppress
from enum import Enum, IntEnum, auto
from typing import TYPE_CHECKING, Final

from rich.console import Console
from rich.table import Table
from rich.text import Text

if TYPE_CHECKING:
    from rich.console import RenderableType


# Names of the environment variables that control behavior.
LOG_VAR: Final[str] = "COOKBOOK_LOG"
PAUSE_VAR: Final[str] = "COOKBOOK_PAUSE"


class Level(IntEnum):
    """Verbosity levels; a higher value means more detail is shown."""

    OFF = 0
    INFO = 1
    DEBUG = 2
    TRACE = 3


class PauseMode(Enum):
    """When to block for the Enter key after a visible message."""

    NONE = auto()
    MARKED = auto()
    ALL = auto()


# Rich style for each level's label.
_STYLES: dict[Level, str] = {
    Level.INFO: "bold cyan",
    Level.DEBUG: "bold yellow",
    Level.TRACE: "dim",
}

# Width of "[debug]" / "[trace]", so message text lines up across levels.
_LABEL_WIDTH: int = 7

# Shared stderr console so logs never mix into the demo's stdout output.
_CONSOLE: Console = Console(stderr=True)


def _read_env[E: Enum](name: str, choices: type[E], default: E) -> E:
    """Parse an environment variable into a member of an enum.

    Args:
        name: Environment variable to read.
        choices: Enum class whose member names are the allowed values.
        default: Member returned when the variable is unset or blank.

    Returns:
        The enum member matching the variable, case-insensitively.

    Raises:
        ValueError: If the variable is set to an unrecognized value.
    """
    # Treat unset and whitespace-only values the same way.
    raw = os.environ.get(name, "").strip()
    if not raw:
        return default
    try:
        return choices[raw.upper()]
    except KeyError:
        # List valid names so the fix is obvious from the error alone.
        valid = ", ".join(member.name.lower() for member in choices)
        msg = f"{name}={raw!r} is invalid; expected one of: {valid}"
        raise ValueError(msg) from None


def current_level() -> Level:
    """Read the active verbosity level from `COOKBOOK_LOG`.

    Returns:
        The configured level, or `Level.OFF` when unset.
    """
    return _read_env(LOG_VAR, Level, Level.OFF)


def current_pause_mode() -> PauseMode:
    """Read the active pause mode from `COOKBOOK_PAUSE`.

    Returns:
        The configured pause mode, or `PauseMode.NONE` when unset.
    """
    return _read_env(PAUSE_VAR, PauseMode, PauseMode.NONE)


def enabled(level: Level) -> bool:
    """Check whether messages at a level are currently visible.

    Useful for skipping expensive message formatting when logging is off.

    Args:
        level: Level to test.

    Returns:
        True if messages at `level` would be printed.
    """
    return level != Level.OFF and level <= current_level()


def _pause() -> None:
    """Block until Enter is pressed, if a human is at the keyboard."""
    # Never hang CI runs or piped invocations waiting for input.
    if not sys.stdin.isatty():
        return
    prompt = Text("  Enter to continue (Ctrl-C aborts) ", style="dim italic")
    # A closed stdn (EOF) simply means "keep going"
    with suppress(EOFError):
        _CONSOLE.input(prompt)


def log(level: Level, message: RenderableType, *, pause: bool = False) -> None:
    """Print a message if its level is visible, then maybe pause.

    Args:
        level: Level the message belongs to.
        message: Text or any Rich renderable (table, panel, ...).
        pause: Ask to pause after this message when the mode is `marked`.
    """
    # Hidden messages do nothing, including never pausing.
    if not enabled(level):
        return
    label = Text(
        f"[{level.name.lower()}]".ljust(_LABEL_WIDTH), style=_STYLES[level]
    )
    if isinstance(message, str):
        # Wrap in Text so brackets in data are not parsed as Rich markup.
        _CONSOLE.print(label, Text(message))
    else:
        # Renderables get their own lines so tables and panels stay intact.
        _CONSOLE.print(label)
        _CONSOLE.print(message)
    mode = current_pause_mode()
    if mode is PauseMode.ALL or (mode is PauseMode.MARKED and pause):
        _pause()


def info(message: RenderableType, *, pause: bool = False) -> None:
    """Log a high-level phase of the demo.

    Args:
        message: Text or Rich renderable to print.
        pause: Ask to pause after this message when the mode is `marked`.
    """
    log(Level.INFO, message, pause=pause)


def debug(message: RenderableType, *, pause: bool = False) -> None:
    """Log per-iteration state of the algorithm.

    Args:
        message: Text or Rich renderable to print.
        pause: Ask to pause after this message when the mode is `marked`.
    """
    log(Level.DEBUG, message, pause=pause)


def trace(message: RenderableType, *, pause: bool = False) -> None:
    """Log fine-grained, per-decision detail.

    Args:
        message: Text or Rich renderable to print.
        pause: Ask to pause after this message when the mode is `marked`.
    """
    log(Level.TRACE, message, pause=pause)


def main() -> None:
    """Show each level, a renderable message, and a requested pause."""
    info("Starting demo; set COOKBOOK_LOG=trace to see every level.")
    debug("Debug messages show per-location state")
    trace("Trace messages show every small decision.")
    table = Table("Variable", "Values")
    table.add_row(LOG_VAR, "off | info | debug | trace")
    table.add_row(PAUSE_VAR, "none | marked | all")
    info(table, pause=True)
    info("Done.")


if __name__ == "__main__":
    main()
