from aoc_service import parse_example
from solutions import day5

example_input = "inputs\\day5example.txt"


def test_day5part_one():
    print("\nRunning test_day5part_one...\n\n")
    examples = parse_example(5)

    for example in examples:
        input = example.input_data
        expected_answer_a = example.answer_a
        assert expected_answer_a == str(day5.part_one(input))


def test_day5part_two():
    print("\nRunning test_day5part_two...\n\n")
    examples = parse_example(5)

    for example in examples:
        input = example.input_data
        expected_answer_b = example.answer_b
        assert expected_answer_b == str(day5.part_two(input))


def test_day5custom():
    print("\nRunning test_day5custom...\n\n")
    input = ""

    actual = ""
    # actual = day5.part_one(input.strip())
    # actual = day5.part_two(input.strip())

    expected = ""
    assert expected == actual