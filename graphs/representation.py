"""Examples of various graph representations."""

from rich.console import Console
from rich.table import Table

GRAPH = """
123
456
789
""".strip()


"""Rows are a list of single characters."""
type Row = list[str]

"""Grids are a list of rows."""
type Grid = list[Row]


def build_grid_from_string(raw: str) -> Grid:
    """Build a 2D array of single characters from a raw string.

    ``list(line.strip())``                      => Transform each kept line
                                                   into a list of tokens
    ``for line in raw.strip().splitlines()``    => Split raw text into lines
    ``if line.strip()``                         => Skip empty lines

    Args:
        raw: The raw string containing the grid.

    Returns:
        A Grid object represented as a list of lists of characters.
    """
    return [
        list(line.strip()) for line in raw.strip().splitlines() if line.strip()
    ]


def print_grid(grid: Grid) -> None:
    """Print a 2D character grid without borders or headers.

    Args:
        grid: A 2D list of single-character strings.
    """
    cols = len(grid[0]) if grid else 0
    table = Table.grid(padding=(0, 1))
    for _ in range(cols):
        table.add_column(justify="center")
    for row in grid:
        table.add_row(*row)
    Console().print(table)


if __name__ == "__main__":
    grid = build_grid_from_string(GRAPH)
    print_grid(grid)
