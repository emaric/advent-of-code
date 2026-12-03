from aoc_service import Example, parse_example
from solutions import day3

example_input = "inputs\\day3example.txt"


def test_day3part_one():
    print("\nRunning test_day3part_one...\n\n")
    # examples = parse_example(3)
    examples = [
        Example(input_lines=["#...#\n.....\n.....\n.....\n#...#"], answer_a="1"),
        Example(input_lines=[".#..#\n.....\n.....\n.#..#\n....."], answer_a="1"),
        Example(input_lines=[".....\n.....\n.##..\n.##..\n....."], answer_a="1"),
        Example(input_lines=["#.###\n.##.#\n##.##\n.#.#.\n.##.#"], answer_a="1"),
        Example(input_lines=["#..#\n.##.\n.##.\n#..#"], answer_a="2"),
        Example(input_lines=["#...#\n.....\n..#.#\n.....\n#.#.#"], answer_a="2"),
        Example(
            input_lines=[
                "#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#"
            ],
            answer_a="2",
        ),
        Example(input_lines=[".##..\n.##.#\n.....\n#.##.\n..##."], answer_a="2"),
        Example(input_lines=["#.#.#\n.....\n#.#.#\n.....\n#.#.#"], answer_a="5"),
        Example(input_lines=["#####\n#####\n#####\n#####\n#####"], answer_a="30"),
    ]

    for example in examples:
        input = example.input_data
        expected_answer_a = example.answer_a
        assert expected_answer_a == str(day3.part_one(input))


def test_day3part_two():
    print("\nRunning test_day3part_two...\n\n")
    # examples = parse_example(3)
    examples = [
        Example(input_lines=["#...#\n.....\n.....\n.....\n#...#"], answer_b="1"),
        Example(input_lines=[".#...\n....#\n.....\n#....\n...#."], answer_b="1"),
        Example(input_lines=["..#..\n.....\n#...#\n.....\n..#.."], answer_b="1"),
        Example(
            input_lines=[
                "....#..\n.......\n#......\n.......\n......#\n.......\n..#...."
            ],
            answer_b="1",
        ),
        Example(
            input_lines=[
                "#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#"
            ],
            answer_b="6",
        ),
        Example(
            input_lines=[
                "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#.."
            ],
            answer_b="6",
        ),
        Example(input_lines=["#.###\n.##.#\n##.##\n.#.#.\n.##.#"], answer_b="5"),
        Example(
            input_lines=[
                "#######\n#######\n#######\n#######\n#######\n#######\n#######"
            ],
            answer_b="196",
        ),
    ]

    for example in examples:
        input = example.input_data
        expected_answer_b = example.answer_b
        assert expected_answer_b == str(day3.part_two(input))


def test_day3custom():
    print("\nRunning test_day3custom...\n\n")
    input = ""

    actual = ""
    # actual = day3.part_one(input.strip())
    # actual = day3.part_two(input.strip())

    expected = ""
    assert expected == actual
