"""Sample raw grid strings and parsed grids for graph and traversal demos."""

from graphs.representation import Grid, build_grid_from_string

SMALL_RAW: str = r"""
123
456
789
"""

MEDIUM_RAW: str = r"""
0123
4567
89AB
CDEF
"""

LARGE_RAW: str = r"""
abcde
fghij
klmno
pqrst
uvwxy
"""

# 3 rows x 5 cols: tests horizontal vs. vertical bounds
WIDE_RAW: str = r"""
12345
6789a
bcdef
"""

# 5 rows x 3 cols: tests deeper vertical paths and narrower row width
TALL_RAW: str = r"""
123
456
789
abc
def
"""

# 4 rows x 6 cols: '.' open cells and '#' walls for blocked neighbors
MAZE_RAW: str = r"""
..#...
.##.#.
....#.
##.#..
"""

# 3 rows x 6 cols: 'S' start, 'G' goal, '.' floor, '#' wall
LABYRINTH_RAW: str = r"""
S.#..G
..#.#.
.#....
"""

# 1 row x 5 cols: single-row boundary case
SINGLE_ROW_RAW: str = r"""
ABCDE
"""

# 5 rows x 1 col: single-column boundary case
SINGLE_COL_RAW: str = r"""
A
B
C
D
E
"""

SMALL_GRID: Grid = build_grid_from_string(SMALL_RAW)
MEDIUM_GRID: Grid = build_grid_from_string(MEDIUM_RAW)
LARGE_GRID: Grid = build_grid_from_string(LARGE_RAW)
WIDE_GRID: Grid = build_grid_from_string(WIDE_RAW)
TALL_GRID: Grid = build_grid_from_string(TALL_RAW)
MAZE_GRID: Grid = build_grid_from_string(MAZE_RAW)
LABYRINTH_GRID: Grid = build_grid_from_string(LABYRINTH_RAW)
SINGLE_ROW_GRID: Grid = build_grid_from_string(SINGLE_ROW_RAW)
SINGLE_COL_GRID: Grid = build_grid_from_string(SINGLE_COL_RAW)
