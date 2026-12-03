from utils import Point, print_grid

TREE = "#"


def get_squares(p: Point, grid: dict):
    squares = []
    east = {}

    _p = p.E
    while _p in grid:
        if grid[_p] == TREE:
            east[_p] = _p.col - p.col
        _p = _p.E

    print("east", east)

    for e, d in east.items():
        s = Point(p.row + d, p.col)
        se = Point(s.row, e.col)
        if s in grid and se in grid and grid[s] == TREE and grid[se] == TREE:
            squares.append({p, e, s, se})

    return squares


def part_one(input: str):
    squares = []

    grid = {}
    p = Point(0, 0)
    trees = []
    for line in input.strip().split("\n"):
        for c in line:
            grid[p] = c
            if c == TREE:
                trees.append(p)
            p = p.E
        p = p.S
        p.col = 0

    for tree in trees:
        s = get_squares(tree, grid)
        squares.extend(s)

    return len(squares)


def part_two(input: str):
    return "-"
