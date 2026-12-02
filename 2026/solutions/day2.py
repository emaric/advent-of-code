from collections import Counter


def part_one(input: str):
    pattern = "roygbv"
    length = len(pattern)
    ans = 0
    cur_loc = 0
    for c in input.strip():
        i = pattern.index(c)
        if i > cur_loc:
            ans += (i - cur_loc)
        elif i == cur_loc:
            ans += length
        else:
            ans += (length - cur_loc) + i
        cur_loc = i

    return ans


def part_two(input: str):
    pattern = "rvbgyo"
    new_ar = []
    colors = Counter(input.strip())
    for c, count in sorted( \
        colors.items(), \
        key=lambda item: pattern.index(item[0])):
        for _ in range(count):
            new_ar.append(c)
    
    return part_one("".join(new_ar))
