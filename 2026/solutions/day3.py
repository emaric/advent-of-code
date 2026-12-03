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

    for e, d in east.items():
        s = Point(p.row + d, p.col)
        se = Point(s.row, e.col)
        if s in grid and se in grid and grid[s] == TREE and grid[se] == TREE:
            squares.append({p, e, s, se})

    return squares


def get_diag_squares(p: Point, grid: dict) -> list:
    squares = []
    east = {}  # _p: [ed, sd]

    _p = p.SE
    while _p in grid:
        if grid[_p] == TREE:
            east[_p] = [_p.col - p.col, _p.row - p.row]
        _p = _p.E
        if _p not in grid:
            _p = _p.S
            _p.col = p.SE.col

    for e, d in east.items():
        a = p
        b = e
        c = Point(b.row + d[0], b.col - d[1])
        d = Point(c.row - d[1], c.col - d[0])
        if c in grid and d in grid and grid[c] == TREE and grid[d] == TREE:
            squares.append({a, b, c, d})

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
        diag_s = get_diag_squares(tree, grid)
        squares.extend(s)
        squares.extend(diag_s)

    return len(squares)
