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

from rich.console import Console

from _shared import demo_log
from graphs import _examples
from graphs.representation import (
    WeightedGraph,
    print_adjacency_list,
    print_traversal_tree,
    print_weighted_graph,
    weighted_graph_to_adjacency_list,
)


def dijkstra[V: Hashable](
    graph: WeightedGraph[V], start: V
) -> tuple[dict[V, int | float], list[V]]:
    """Compute shortest distances from `start` to reachable vertices.

    Args:
        graph: Weighted adjacency mapping each vertex to a list of
            `(neighbor, weight)` tuples.
        start: Source vertex where shortest-path distances begin.

    Returns:
        Mapping from each reachable vertex to its shortest path distance
        from `start`.

    Raises:
        ValueError: If `start` is not in `graph` or any traversed edge has a
            negative weight.
    """
    demo_log.info(
        f"Starting Dijkstra shortest-path search from {start!r} across "
        f"{len(graph)} vertex/vertices.",
        pause=True,
    )
    if start not in graph:
        msg = f"Start node {start!r} is not in given graph"
        raise ValueError(msg)
    distances: dict[V, int | float] = {start: 0}
    # The heap compares nodes on distance tiles, so they must be orderable.
    queue: list[tuple[int | float, V]] = [(0, start)]
    settled: set[V] = set()
    order: list[V] = []
    demo_log.trace(f"Initialized queue with start vertex {start!r}.")

    while queue:
        distance, node = heapq.heappop(queue)
        demo_log.debug(
            f"Popped candidate ({distance}, {node!r}); "
            f"remaining queue size={len(queue)}.",
            pause=True,
        )

        if node in settled:
            demo_log.trace(
                f"Skipping stale entry for already-settled {node!r}."
            )
            continue
        settled.add(node)
        order.append(node)

        demo_log.trace(f"Checking outgoing edges for {node!r}.")
        for neighbor, weight in graph[node]:
            if weight < 0:
                msg = (
                    f"Negative edge weight {weight!r} on {node!r} "
                    f"-> {neighbor!r}."
                )
                raise ValueError(msg)
            new_distance = distance + weight
            best = distances.get(neighbor)
            if best is None or new_distance < best:
                distances[neighbor] = new_distance
                heapq.heappush(queue, (new_distance, neighbor))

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
    distances, order = dijkstra(example, "A")
    print_traversal_tree(adj, "A", order, title="Dijkstra", console=console)
    console.print(distances)


if __name__ == "__main__":
    _main()
