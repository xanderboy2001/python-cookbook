from representation import AdjacencyList
from representation import (
    Grid,
    print_adjacency_list,
    grid_to_adjacency_list,
    GRAPH,
    build_grid_from_string,
)
from collections import deque


def breadth_first_search(grid: Grid, start):

    # 1. Get connections as adjacency list
    adjacencyList: AdjacencyList = grid_to_adjacency_list(grid)

    for item in adjacencyList:
        print(item)
    return


if __name__ == "__main__":
    breadth_first_search(grid=build_grid_from_string(GRAPH), start="1")
