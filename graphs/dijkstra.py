"""Find shortest distances from one node using Dijkstra's algorithm.

Meta:
    Topic: graphs
    Pattern: shortest-path
    Complexity: Time O((V + E) log V), Space O(V + E)
    Stability: core-copyable

Summary:
    Iterative Dijkstra over a weighted adjacency list, using a binary heap.
    The closest unsettled vertex is settled next, and its outgoing edges are
    relaxed. Outdated heap entries are skipped when popped.

Complexity:
    Time: O((V + E) log V)
    Space: O(V + E)

When to use:
    - Shortest paths from one source when edge weights are non-negative.
    - Prefer BFS when unweighted, or Bellman-Ford with negative weights.

Invariants / assumptions:
    - Edge weights are zero or greater.
    - A settled vertex already has its final shortest distance.

Edge cases:
    - Unreachable vertices are absent from the returned distances.
    - Vertices with no outgoing edges may be omitted as graph keys.
    - A negative weight raises only if its edge is traversed.

Adapting:
    - Record each vertex's predecessor during relaxation to rebuild paths.

Usage:
    mise run play:trace graphs/dijkstra.py
"""

import heapq
from collections.abc import Hashable
from itertools import count

from rich.console import Console

from _shared import demo_log
from graphs import _examples
from graphs.representation import (
    print_adjacency_list,
    print_traversal_tree,
    print_weighted_graph,
    weighted_graph_to_adjacency_list,
)

# --- Copy-pastable core types & algorithms ---

type WeightedGraph[V: Hashable] = dict[V, list[tuple[V, int]]]


def dijkstra[V: Hashable](
    graph: WeightedGraph[V], start: V
) -> tuple[dict[V, int], list[V]]:
    """Compute shortest distances from `start` to reachable vertices.

    Meta:
        Kind: core
        Target: graph

    Complexity:
        Time: O((V + E) log V)
        Space: O(V + E)

    Args:
        graph: Weighted adjacency mapping each vertex to a list of
            `(neighbor, weight)` tuples.
        start: Source vertex where shortest-path distances begin.

    Returns:
        A `(distance, order)` pair: the shortest distance to each reachable
            vertex, and the vertices in the order they were settles.

    Raises:
        ValueError: If `start` is not in `graph` or any traversed edge has a
      negative weight.

    Example:
        >>> dijkstra({"A": [("B", 2)]}, "A")
        ({'A': 0, 'B': 2}, ['A', 'B'])
    """
    if start not in graph:
        msg = f"Start node {start!r} is not in given graph"
        raise ValueError(msg)

    distances: dict[V, int] = {start: 0}
    # The counter breaks distance ties, so vertices never need to be orderable.
    tie_breaker = count()
    queue: list[tuple[int, int, V]] = [(0, next(tie_breaker), start)]
    settled: set[V] = set()
    order: list[V] = []

    while queue:
        distance, _, node = heapq.heappop(queue)

        # A shorter entry for this vertex was already processed.
        if node in settled:
            continue

        settled.add(node)
        order.append(node)

        # Sink vertives may not appear as keys.
        for neighbor, weight in graph[node]:
            if weight < 0:
                msg = (
                    f"Negative edge weight {weight!r} on {node!r} "
                    f"-> {neighbor!r}."
                )
                raise ValueError(msg)
            new_distance = distance + weight
            best = distances.get(neighbor)
            # Relax the edge when this route is the first or a shorteer one.
            if best is None or new_distance < best:
                distances[neighbor] = new_distance
                heapq.heappush(
                    queue, (new_distance, next(tie_breaker), neighbor)
                )

    return distances, order


# --- Demo / instrumentation layer ---


def _dijkstra_demo[V: Hashable](
    graph: WeightedGraph[V], start: V
) -> tuple[dict[V, int], list[V]]:
    demo_log.info(
        f"Starting Dijkstra shortest-path search from {start!r} across "
        f"{len(graph)} vertex/vertices.",
        pause=True,
    )
    if start not in graph:
        msg = f"Start node {start!r} is not in given graph"
        raise ValueError(msg)
    distances: dict[V, int] = {start: 0}
    # The counter breaks distance ties, so vertices never need to be orderable.
    tie_breaker = count()
    queue: list[tuple[int, int, V]] = [(0, next(tie_breaker), start)]
    settled: set[V] = set()
    order: list[V] = []
    demo_log.trace(f"Initialized queue with start vertex {start!r}.")

    while queue:
        distance, _, node = heapq.heappop(queue)
        demo_log.debug(
            f"Popped candidate ({distance}, {node!r}); "
            f"remaining queue size={len(queue)}.",
            pause=True,
        )

        # A shorter entry for this vertex was already processed.
        if node in settled:
            demo_log.trace(
                f"Skipping stale entry for already-settled {node!r}."
            )
            continue
        settled.add(node)
        order.append(node)

        demo_log.trace(f"Checking outgoing edges for {node!r}.")
        # Sink vertives may not appear as keys.
        for neighbor, weight in graph[node]:
            if weight < 0:
                msg = (
                    f"Negative edge weight {weight!r} on {node!r} "
                    f"-> {neighbor!r}."
                )
                raise ValueError(msg)
            new_distance = distance + weight
            best = distances.get(neighbor)
            # Relax the edge when this route is the first or a shorteer one.
            if best is None or new_distance < best:
                distances[neighbor] = new_distance
                heapq.heappush(
                    queue, (new_distance, next(tie_breaker), neighbor)
                )

    demo_log.info(
        f"Finished Dijkstra search from {start!r}; "
        f"reached {len(distances)} vertex/vertices."
    )

    return distances, order


def _main() -> None:
    """Run the Dijkstra demo and print graph representations with Rich."""
    example: WeightedGraph[str] = _examples.SMALL_WEIGHTED
    console = Console()
    demo_log.info("Preparing weighted graph representations.", pause=True)
    print_weighted_graph(example, console)
    adj = weighted_graph_to_adjacency_list(example)
    print_adjacency_list(adj, console)
    distances, order = _dijkstra_demo(example, "A")
    assert distances, order == dijkstra(example, "A")
    print_traversal_tree(adj, "A", order, title="Dijkstra", console=console)
    console.print(distances)


if __name__ == "__main__":
    _main()
