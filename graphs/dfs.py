"""Depth-first search (DFS) traversal for graphs.

Meta:
    Topic: graphs
    Pattern: traversal
    Complexity: Time O(V + E), Space O(V)
    Stability: core-copyable

Summary:
    Implements recursive depth-first search over adjacency lists with a
    copy-pasteable core function paired with a private demo function that
    mirrors the traversal while emitting verbose `info`, `debug`, and `trace`
    logs.

Complexity:
    Time: O(V + E) for adjacency-list traversal
    Space: O(V) for visited tracking, recursion stack, and visit order

When to use:
    - Exploring deep branches, topological ordering, cycle detection, or
      enumerating connected components.
    - Prefer BFS when unweighted shortest paths or level-by-level order is
      required.

Invariants:
    - Vertices are added to the shared `visited` set before recursing so each
      reachable vertex is expanded at most once.
    - Recursion depth is bounded by the number of vertices in the active
      component.

Edge cases:
    - Disconnected graphs, isolated vertices with no outgoing edges,
      self-loops, and cycles.

Adapting:
    - Pass a pre-populated `visited` set to continue traversal across
      disconnected components.
    - Convert to an iterative stack if recursion limits are a concern.

Usage:
    mise run play:trace graphs/dfs.py
"""

from collections.abc import Hashable

from rich.console import Console

from _shared import demo_log
from graphs import _examples
from graphs.representation import print_adjacency_list, print_traversal_tree

# --- Copy-pastable core types & algorithms ---

type Coord = tuple[int, int]
type AdjacencyList[V: Hashable] = dict[V, list[V]]


def adjacency_list_traversal_dfs_recursive[T: Hashable](
    adj: AdjacencyList[T],
    node: T,
    visited: set[T] | None = None,
) -> list[T]:
    """Traverse an adjacency list depth-first from `node`.

    Meta:
        Kind: core
        Target: adjacency-list

    Complexity:
        Time: O(V + E)
        Space: O(V)

    Args:
        adj: Adjacency list mapping each vertex to outgoing neighbors.
        node: Starting vertex for this recursive call.
        visited: Optional mutable set tracking vertices already visited.

    Returns:
        Vertices visited in DFS pre-order from `node`.
    """
    seen: set[T] = set() if visited is None else visited
    seen.add(node)
    order: list[T] = [node]

    for neighbor in adj.get(node, []):
        if neighbor in seen:
            continue
        order.extend(
            adjacency_list_traversal_dfs_recursive(
                adj=adj, node=neighbor, visited=seen
            )
        )

    return order


def adjacency_list_traversal_dfs_iterative[T: Hashable](
    adj: AdjacencyList[T], start: T
) -> list[T]:
    """Traverse an adjacency list depth-first using an explicit stack.

    Meta:
        Kind: core
        Target: adjacency-list

    Complexity:
        Time: O(V + E)
        Space: O(V + E)

    Args:
        adj: Adjacency list mapping each vertex to outgoing neighbors.
        start: Starting vertex.

    Returns:
        Vertices visited in DFS pre-order from `start`.
    """
    visited: set[T] = set()
    stack: list[T] = [start]
    order: list[T] = []

    while stack:
        current = stack.pop()
        if current not in visited:
            visited.add(current)
            order.append(current)
            stack.extend(reversed(adj.get(current, [])))

    return order


# --- Demo / instrumentation layer ---


def _adjacency_list_traversal_dfs_iterative_demo[T: Hashable](
    adj: AdjacencyList[T], start: T
) -> list[T]:
    demo_log.info(
        f"Starting iterative DFS across "
        f"{len(adj)} vertex/vertices from {start!r}.",
        pause=True,
    )

    visited: set[T] = set()
    stack: list[T] = [start]
    order: list[T] = []
    demo_log.trace(f"Initialized visited={visited!r} and stack={stack!r}.")

    step = 0
    while stack:
        step += 1
        current = stack.pop()
        demo_log.debug(f"Step {step}: popped {current!r}", pause=True)

        if current in visited:
            demo_log.trace(
                f"Step {step}: skipping {current!r}: already visited."
            )
            continue
        visited.add(current)
        order.append(current)
        neighbors = list(reversed(adj.get(current, [])))
        stack.extend(neighbors)
        demo_log.debug(f"Step {step}: pushed {neighbors!r} (stack={stack!r}).")

    demo_log.info(
        f"Completed adjacency-list DFS: visited {len(order)} "
        f"vertex/vertices in {step} step(s)."
    )
    return order


def _adjacency_list_traversal_dfs_recursive_demo[T: Hashable](
    adj: AdjacencyList[T],
    node: T,
    visited: set[T] | None = None,
    step: int = 0,
    depth: int = 0,
) -> list[T]:
    if step == 0:
        demo_log.info(
            "Starting recursive DFS across "
            f"{len(adj)} vertex/vertices from {node!r}.",
            pause=True,
        )

    step += 1
    seen: set[T] = set() if visited is None else visited
    neighbors = adj.get(node, [])
    seen.add(node)
    order: list[T] = [node]

    demo_log.trace(
        f"Step {step} (depth={depth}): initialized visited_count={len(seen)} "
        f"at {node!r}."
    )
    demo_log.debug(
        f"Step {step} (depth={depth}): visiting {node!r} "
        f"(neighbors={len(neighbors)}, order={order!r}).",
        pause=True,
    )

    for neighbor in neighbors:
        demo_log.trace(
            f"Step {step} (depth={depth}): inspecting edge {node!r} -> "
            f"{neighbor!r}."
        )
        if neighbor in seen:
            demo_log.trace(
                f"Step {step} (depth={depth}): skipping {neighbor!r}: "
                "already visited."
            )
            continue

        demo_log.info(
            f"Step {step} (depth={depth}): descending {node!r} -> "
            f"{neighbor!r}."
        )
        sub_order = _adjacency_list_traversal_dfs_recursive_demo(
            adj=adj, node=neighbor, visited=seen, step=step, depth=depth + 1
        )
        step += len(sub_order)
        order.extend(sub_order)
        demo_log.debug(
            f"Step {step} (depth={depth}): returned from {neighbor!r} "
            f"to {node!r} (visited_count={len(seen)})."
        )

    demo_log.trace(
        f"Step: {step} (depth={depth}): finished exploring {node!r} "
        f"(subtree_size={len(order)})."
    )
    if depth == 0:
        demo_log.info(
            f"Completed recursive DFS: visited {len(order)} vertex/vertices."
        )
    return order


def _main() -> None:
    adj_list: AdjacencyList[Coord] = _examples.SMALL_ADJ
    start: Coord = (0, 0)
    console = Console()

    print_adjacency_list(adj_list, console)
    dfs_order_recursive = _adjacency_list_traversal_dfs_recursive_demo(
        adj=adj_list, node=start
    )
    assert dfs_order_recursive == adjacency_list_traversal_dfs_recursive(
        adj=adj_list, node=start
    )
    print_traversal_tree(
        adj_list,
        start,
        dfs_order_recursive,
        title="DFS (Recursive)",
        console=console,
    )
    dfs_order_iterative = _adjacency_list_traversal_dfs_iterative_demo(
        adj=adj_list, start=start
    )
    assert dfs_order_iterative == adjacency_list_traversal_dfs_iterative(
        adj=adj_list, start=start
    )
    print_traversal_tree(
        adj_list,
        start,
        dfs_order_iterative,
        title="DFS (Iterative)",
        console=console,
    )
    console.print({
        "dfs_order_recursive": dfs_order_recursive,
        "dfs_order_iterative": dfs_order_iterative,
    })


if __name__ == "__main__":
    _main()
