"""Depth-first search (DFS) traversal of a graph stored as an adjacency list.

This module provides a recursive DFS that visits every vertex reachable from a
starting vertex, following neighbors in the order the adjacency list stores
them. It works with any hashable vertex type, and progress is reported through
`demo_log`. The traversal does not return the visit order; callers can pass in
their own `visited` set to collect the reached vertices.

Public functions:
    adjacency_list_traversal_dfs_recursive: Traverse an adjacency list
        depth-first from a given vertex.

Typical usage example:

    visited: set[tuple[int, int]] = set()
    adjacency_list_traversal_dfs_recursive(
        adj=_examples.SMALL_ADJ, node=(0, 0), visited=visited
    )

When run as a script, the module traverses `_examples.SMALL_ADJ` starting at
vertex `(0, 0)`.
"""

from collections.abc import Hashable
from typing import TYPE_CHECKING

from _shared import demo_log

if TYPE_CHECKING:
    from graphs.representation import AdjacencyList, Coord

from graphs import _examples


def adjacency_list_traversal_dfs_recursive[T: Hashable](
    adj: AdjacencyList[T],
    node: T,
    visited: set[T] | None = None,
    step: int = 0,
) -> None:
    """Traverse an adjacency list depth-first from `node` using recursion.

    Args:
        adj: Adjacency list mapping each vertex to its outgoing neighbors.
        node: Starting vertex for the current recursive call.
        visited: Mutable set tracking vertices already visited in this run.
        step: Current traversal step counter (`0` on the initial call).

    Time Complexity:
        O(V + E) in the worst case, visiting each reachable vertex once and
        inspecting its outgoing edges.

    Space Complexity:
        O(V) for the `visited` set and recursion call stack in the worst
        case (such as linear chain of V vertices).
    """
    if step == 0:
        demo_log.info(
            "Starting recursive DFS traversal on adjacency-list across "
            f"{len(adj)} vertices from {node!r}.",
            pause=True,
        )

    step += 1

    # Materialize visited set so clalers do not have to pass them.
    if visited is None:
        demo_log.trace("No `visited` set provided: initializing an empty set.")
        visited: set[T] = set()

    neighbors = adj.get(node, [])
    visited.add(node)
    demo_log.debug(
        f"Step {step}: visited {node} with {len(neighbors)} "
        f"neighbor(s) (visited count={len(visited)}).",
        pause=True,
    )

    for neighbor in neighbors:
        if neighbor in visited:
            demo_log.trace(
                f"Step {step}: skipping neighbor {neighbor!r} of "
                f"{node!r}: already visited."
            )
            continue

        demo_log.info(
            f"Step {step}: recursing from {node!r} to {neighbor!r} "
            f"(step={step}, visited_count={len(visited)})."
        )
        adjacency_list_traversal_dfs_recursive(
            adj=adj, node=neighbor, visited=visited, step=step
        )

    demo_log.info(f"Step {step}: finished exploring neighbors of {node!r}.")


if __name__ == "__main__":
    adj_list = _examples.SMALL_ADJ
    start: Coord = (0, 0)
    adjacency_list_traversal_dfs_recursive(adj=adj_list, node=start)
