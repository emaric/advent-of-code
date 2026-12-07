from aoc_service import Example, parse_example
from solutions import day4

example_input = "inputs\\day4example.txt"


def test_day4part_one():
    print("\nRunning test_day4part_one...\n\n")
    examples = parse_example(4)
    examples.append(Example(["g???ry?"], "3"))
    examples.append(Example(["b?y?"], "3"))
    examples.append(Example(["????r?o?"], "3"))
    examples.append(Example(["o???b?g"], "5"))
    examples.append(Example(["??oyo??v"], "6"))
    examples.append(Example(["??b?g"], "3"))
    examples.append(Example(["??v?gg??"], "4"))
    examples.append(Example(["yrrorrrrrrrrrrrrrrrrrrrrrrrrrrrrr?"], "33"))
    examples.append(Example(["rorov"], "5"))
    examples.append(Example(["y?????r"], "4"))
    examples.append(Example(["bvb"], "2"))
    examples.append(Example(["gbbrgg"], "5"))
    examples.append(Example(["ygory"], "4"))
    examples.append(Example(["o?rr???"], "4"))
    examples.append(Example(["?rr"], "1"))
    examples.append(Example(["???ro?o"], "2"))
    examples.append(Example(["???rr?"], "1"))
    examples.append(Example(["??b?bb"], "1"))
    examples.append(Example(["b?o?y??y"], "3"))
    examples.append(Example(["roygbv"], "6"))
    examples.append(Example(["rrrrrrrb"], "8"))
    examples.append(Example(["y???v?gy"], "5"))
    # examples.append(Example([""], ""))

    for example in examples:
        input = example.input_data
        expected_answer_a = example.answer_a
        assert expected_answer_a == str(day4.part_one(input))


def test_day4part_two():
    print("\nRunning test_day4part_two...\n\n")
    examples = [
        Example(
            "rro??\n?g\n?g???\n??r?????\n??g?\n??\nyy?v?o\n???v\nb?g??\n?y??v?or\n????r?o\n??\n?????\n?r??v?r",
            answer_b="16",
        )
    ]

    for example in examples:
        input = example.input_data
        expected_answer_b = example.answer_b
        assert expected_answer_b == str(day4.part_two(input))


def test_day4custom():
    print("\nRunning test_day4custom...\n\n")
    input = ""

    actual = ""
    # actual = day4.part_one(input.strip())
    # actual = day4.part_two(input.strip())

    expected = ""
    assert expected == actual
