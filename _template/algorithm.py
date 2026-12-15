"""One-line summary of the algorithm.

How it works:
    Describe the mechanics in a few sentences.

Invariant / assumptions:
    State the core invariant and any assumptions (e.g. unweighted edges,
    admissible heuristic, sorted input).

Complexity:
    Time: O(?)
    Space: O(?)

Failure modes / edge cases:
    - Empty input.
    - Describe what breaks the assumptions above.

Adapting:
    - Swap the data structure for ...
    - Customize ... for your own types.

Example:
    >>> solve([3, 1, 2])
    [1, 2, 3]
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Sequence


def solve[T: (int, float, str)](items: Sequence[T]) -> list[T]:
    """Replace with real algorithm.

    Args:
        items: Input sequence.

    Returns:
        The result.
    """
    return sorted(items)


def main() -> None:
    """Run a small demo with sample input and output."""
    sample = [3, 1, 2]
    print(f"input:  {sample}")
    print(f"output: {solve(sample)}")


if __name__ == "__main__":
    main()
