import re

from utils import Point


def parse(record: dict, record_info: dict, target_key) -> Point:
    result = None
    if target_key not in record:
        info = record_info[target_key]
        if info.startswith("at"):
            m = re.search(r"at (\d+),(\d+)", info)
            result = Point(int(m.group(1)), int(m.group(2)))
            print(info, result)
        elif "from" in info:
            m = re.search(r"([\-|\+]\d+),([\-|\+]\d+) from (\w+)", info)
            row = int(m.group(1))
            col = int(m.group(2))
            from_key = m.group(3)
            print("from_key", from_key)
            from_point = parse(record, record_info, from_key.strip())
            print("from_point", from_point)
            result = Point(from_point.row + row, from_point.col + col)
        elif info.startswith("between"):
            m = re.search(r"between (\w+) and (\w+)", info)
            X = parse(record, record_info, m.group(1))
            Y = parse(record, record_info, m.group(2))

            min_point = min(X, Y)
            max_point = max(X, Y)
            diff = max_point - min_point
            print("diff", diff)

            result = Point(
                int(min_point.row + diff.row / 2), int(min_point.col + diff.col / 2)
            )
        else:
            raise NotImplementedError()

        record[target_key] = result
        return result
    else:
        return record[target_key]


def part_one(input: str):
    record_info = {}
    for line in input.strip().split("\n"):
        value, info = line.split(" is ")
        record_info[value] = info

    record = {}
    target = "SHOVEL"
    shovel = parse(record, record_info, target)

    return f"{shovel.row},{shovel.col}"


def part_two(input: str):
    return "-"
