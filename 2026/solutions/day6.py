import re

from utils import Point, print_grid


class TopSideGrid:
    grid: dict
    grid_source: dict
    corners: list
    NW_CORNER: Point
    NE_CORNER: Point

    def __init__(
        self, grid_source: dict, corners: list, start_value, east_value, south_value
    ):
        self.grid_source = grid_source
        self.corners = corners
        self.grid = {}
        self._fill(start_value, east_value, south_value)

    def _fill(self, start_value, east_value, south_value):
        start = Point(0, 0)
        self.NW_CORNER = start

        self.grid[start] = start_value
        self.grid[start.E] = east_value
        self.grid[start.S] = south_value
        self.grid[start.SE] = self._find_se(start, start.E, start.S)
        self.grid[start.E.E] = self._find_e(w=start.E, other_val=self.grid[start.SE])

        p = start.E
        while self.grid[p] not in self.corners:
            self._fill_nw_to_ne(p)
            p = p.E

        self.NE_CORNER = p

    def _fill_nw_to_ne(self, start: Point):
        self.grid[start.SE] = self._find_se(start, start.E, start.S)
        value = self._find_e(start.E, self.grid[start.SE])
        if value:
            self.grid[start.E.E] = value

    def _find_se(self, nw: Point, n: Point, w: Point):
        value = self.grid_source[self.grid[n]] & self.grid_source[self.grid[w]] - {
            self.grid[nw]
        }
        if len(value) == 0:
            return None
        return value.pop()

    def _find_e(self, w: Point, other_val):
        connections = set(self.grid_source[self.grid[w]])
        connections.remove(other_val)
        connections.remove(self.grid[w.W])

        if len(connections) == 0:
            return None
        return connections.pop()

    def print(self):
        print_grid(self.grid)


class PartialGrid:
    grid: dict
    grid_source: dict

    NW_CORNER: Point
    NE_CORNER: Point
    SE_CORNER: Point

    def __init__(self, grid_source: dict, grid_a: TopSideGrid, grid_b: TopSideGrid):
        self.grid_source = grid_source
        self.grid = grid_a.grid.copy()
        self.NW_CORNER = grid_a.NW_CORNER
        self.NE_CORNER = grid_a.NE_CORNER

        p = grid_a.NE_CORNER.S.S
        p_b = grid_b.NW_CORNER.E.E
        while p_b in grid_b.grid:
            self.grid[p] = grid_b.grid[p_b]
            self.grid[p.W] = grid_b.grid[p_b.S]
            p = p.S
            p_b = p_b.E

        self.SE_CORNER = p.N

    def find_middle_value(self):
        n_point = Point(0, int(self.NE_CORNER.col / 2))
        e_point = Point(int(self.SE_CORNER.row / 2), 0)
        mid_point = Point(e_point.row, n_point.col)
        self._fill_middle_from_n(n_point, mid_point)

        return self.grid[mid_point]

    def _fill_middle_from_n(self, n_point, end_point):
        w, s, e = (
            self.grid.get(n_point.SW, None),
            self.grid.get(n_point.S, None),
            self.grid.get(n_point.SE, None),
        )
        if w is None or s is None or e is None or n_point == end_point:
            return

        mid_conns = self.grid_source[s].copy()
        mid_conns.remove(w)
        mid_conns.remove(e)
        mid_conns.remove(self.grid[n_point])

        target = n_point.S.S
        for c in self.grid_source[w] - {s}:
            i = self.grid_source[c] & mid_conns
            if i:
                self.grid[target.W] = c
                break

        for c in self.grid_source[e] - {s}:
            i = self.grid_source[c] & mid_conns
            if i:
                self.grid[target.E] = c
                self.grid[target] = i.pop()
                break

        self._fill_middle_from_n(target.N, end_point)

    def fill_remaining(self):
        start = self.NW_CORNER.E
        e_end = self.NE_CORNER
        end_point = self.SE_CORNER

        p = start
        while p < e_end:
            self._fill_middle_from_n(p, end_point)
            p = p.E


class Grid:
    grid: dict
    NW_CORNER: Point
    NE_CORNER: Point
    SE_CORNER: Point
    SW_CORNER: Point

    def __init__(self, grid: PartialGrid):
        self.grid = grid.grid
        grid.fill_remaining()

        self.NW_CORNER = grid.NW_CORNER
        self.NE_CORNER = grid.NE_CORNER
        self.SE_CORNER = grid.SE_CORNER
        self.SW_CORNER = Point(grid.SE_CORNER.row, 0)

    def find_by_value(self, value):
        for p, val in self.grid.items():
            if val == value:
                return p

        raise ValueError(f"{value} not found.")

    def find_middle(self) -> Point:
        east_end = Point(0, 0)
        while east_end in self.grid:
            east_end = east_end.E
        east_end = east_end.W

        south_end = Point(0, 0)
        while south_end in self.grid:
            south_end = south_end.S
        south_end = south_end.N

        n_point = Point(0, int(east_end.col / 2))
        e_point = Point(int(south_end.row / 2), 0)
        mid_point = Point(e_point.row, n_point.col)
        return mid_point

    def flip_v(self):
        mid = self.find_middle()
        up = mid.N
        up.col = 0
        down = mid.S
        down.col = 0

        while up in self.grid:
            while up in self.grid:
                self.grid[up], self.grid[down] = self.grid[down], self.grid[up]
                up = up.E
                down = down.E
            up = up.N
            up.col = 0
            down = down.S
            down.col = 0

    def flip_h(self):
        mid = self.find_middle()
        left = mid.W
        left.row = 0
        right = mid.E
        right.row = 0

        while left in self.grid:
            while left in self.grid:
                self.grid[left], self.grid[right] = self.grid[right], self.grid[left]
                left = left.S
                right = right.S
            left = left.W
            left.row = 0
            right = right.E
            right.row = 0

    def print_grid(self, target):
        import sys

        p = Point(0, 0)
        keys = self.grid.keys()
        while p in keys:
            value = self.grid[p]
            if value in [1, 2, 3, target]:
                if value == target:
                    sys.stdout.write("*")
                else:
                    sys.stdout.write(str(value))
            else:
                if p == Point(47, 30):
                    sys.stdout.write("A")
                elif p == Point(29, 59):
                    sys.stdout.write("B")
                elif p == Point(56, 35):
                    sys.stdout.write("C")
                sys.stdout.write(".")

            sys.stdout.flush()
            p = p.E
            if p not in keys:
                sys.stdout.write("\n")
                p = p.S
                p.col = 0


def parse_input(input: str) -> PartialGrid:
    grid = {}
    for line in input.strip().split("\n"):
        regex = re.finditer(r"\d+", line)
        ids = [int(m.group()) for m in regex]

        id = ids.pop(0)

        if id in grid:
            grid[id] = grid[id] | set(ids)
        else:
            grid[id] = set(ids)

        for connection in ids:
            if connection in grid:
                grid[connection].add(id)
            else:
                grid[connection] = {id}

    corners = [corner for corner, _ in grid.items() if len(_) == 2]

    start = corners[0]
    _grid_a = TopSideGrid(grid, corners, start, *grid[start])

    start_b = _grid_a.NE_CORNER
    _grid_b = TopSideGrid(
        grid,
        corners,
        _grid_a.grid[start_b],
        _grid_a.grid[start_b.S],
        _grid_a.grid[start_b.W],
    )

    _grid = PartialGrid(grid, _grid_a, _grid_b)

    return _grid


def get_new_points(grid, target) -> set:
    points = set()
    for v, to_p in target.items():
        from_p = grid.find_by_value(v)
        new_p = to_p - from_p
        points.add(new_p)
        # print(v, "new_p", new_p, "from", from_p, "to", to_p)

    return points


def sort_points(points, condition):
    return [v for v, _ in sorted(points, key=lambda item: condition(item[1]))]


def part_one(input: str):
    grid = parse_input(input)
    return grid.find_middle_value()


def part_two(input: str):
    pgrid = parse_input(input)
    grid = Grid(pgrid)

    target_value = 2026
    target = {1: Point(47, 30), 2: Point(29, 59), 3: Point(56, 35)}
    if len(input) < 40:
        target_value = 7
        target = {1: Point(11, 20), 2: Point(10, 22), 3: Point(12, 20)}

    # sort by row
    sort_by_row = lambda p: p.row
    a = sort_points(target.items(), sort_by_row)
    b = sort_points(
        {v: grid.find_by_value(v) for v in range(1, 4)}.items(), sort_by_row
    )
    if a != b:
        grid.flip_v()

    # sort by col
    sort_by_col = lambda p: p.col
    a = sort_points(target.items(), sort_by_col)
    b = sort_points(
        {v: grid.find_by_value(v) for v in range(1, 4)}.items(), sort_by_col
    )
    if a != b:
        grid.flip_h()

    points = get_new_points(grid, target)
    # grid.print_grid(target_value)

    ans = grid.find_by_value(target_value) + points.pop()
    return f"{ans.row},{ans.col}"
