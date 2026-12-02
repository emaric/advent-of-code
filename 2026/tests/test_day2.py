from aoc_service import parse_example, Example
from solutions import day2

example_input = "inputs\\day2example.txt"


def test_day2part_one():
    print("\nRunning test_day2part_one...\n\n")
    # examples = parse_example(2)
    examples = [
        Example(input_lines=["obbvb"], answer_a="16"),
        Example(input_lines=["roygbv"], answer_a="11"),
        Example(input_lines=["vbgyor"], answer_a="30"),
        Example(input_lines=["vvvvvv"], answer_a="35")
    ]

    for example in examples:
        input = example.input_data
        expected_answer_a = example.answer_a
        assert expected_answer_a == str(day2.part_one(input))


def test_day2part_two():
    print("\nRunning test_day2part_two...\n\n")
    # examples = parse_example(2)
    examples = [
        Example(input_lines=["rybryb"], answer_b="32"),
        Example(input_lines=["vrvbvg"], answer_b="33"),
        Example(input_lines=["groovyyoyo"], answer_b="55"),
        Example(input_lines=["roygbvroygbvroygbv"], answer_b="103")
    ]

    for example in examples:
        input = example.input_data
        expected_answer_b = example.answer_b
        assert expected_answer_b == str(day2.part_two(input))


def test_day2custom():
    print("\nRunning test_day2custom...\n\n")
    input = ""

    actual = ""
    # actual = day2.part_one(input.strip())
    # actual = day2.part_two(input.strip())

    expected = ""
    assert expected == actual