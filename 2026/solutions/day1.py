def part_one(input: str, least_common=False):
    in_dict = {}
    for line in input.strip().split("\n"):
        n = int(line)
        if n in in_dict:
            in_dict[n] += 1
        else:
            in_dict[n] = 1

    ans = 1
    for item in sorted(in_dict.items(), key=lambda i: i[1], reverse=least_common)[-3:]:
        ans *= item[0]

    return ans


def part_two(input: str):
    return part_one(input, least_common=True)


if __name__ == "__main__":
    import sys

    data = sys.stdin.read().strip()
    print(part_one(data))
    print(part_two(data))
