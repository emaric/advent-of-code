from aoc_service import parse_example
from solutions import day7

example_input = "inputs\\day7example.txt"


def test_day7part_one():
    print("\nRunning test_day7part_one...\n\n")
    examples = parse_example(7)

    for example in examples:
        input = example.input_data
        expected_answer_a = example.answer_a
        assert expected_answer_a == str(day7.part_one(input))


def test_day7part_two():
    print("\nRunning test_day7part_two...\n\n")
    examples = parse_example(7)

    for example in examples:
        input = example.input_data
        expected_answer_b = example.answer_b
        assert expected_answer_b == str(day7.part_two(input))


def test_day7custom():
    print("\nRunning test_day7custom...\n\n")
    input = ""

    actual = ""
    # actual = day7.part_one(input.strip())
    # actual = day7.part_two(input.strip())

    expected = ""
    assert expected == actual