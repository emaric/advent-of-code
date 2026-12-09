from aoc_service import parse_example
from solutions import day6

example_input = "inputs\\day6example.txt"


def test_day6part_one():
    print("\nRunning test_day6part_one...\n\n")
    examples = parse_example(6)

    for example in examples:
        input = example.input_data
        expected_answer_a = example.answer_a
        assert expected_answer_a == str(day6.part_one(input))


def test_day6part_two():
    print("\nRunning test_day6part_two...\n\n")
    examples = parse_example(6)

    for example in examples:
        input = example.input_data
        expected_answer_b = example.answer_b
        assert expected_answer_b == str(day6.part_two(input))


def test_day6custom():
    print("\nRunning test_day6custom...\n\n")
    input = ""

    actual = ""
    # actual = day6.part_one(input.strip())
    # actual = day6.part_two(input.strip())

    expected = ""
    assert expected == actual