import math
from itertools import combinations_with_replacement, permutations

QMARK = "?"


class BarCode:
    text: str

    def __init__(self, text: str):
        self.text = text

    @property
    def length(self):
        return len(self.text)

    @property
    def _unique_letters(self):
        return set(self.text) - {"?"}

    def _is_seq_valid(self, seq: str) -> bool:
        check = math.ceil(self.length / len(seq))
        seq = seq * check
        seq = seq[: self.length]
        for i, ch in enumerate(self.text):
            if ch != "?" and seq[i] != ch:
                return False
        return True

    def _replace_qmarks(self, seq: str, combo: set):
        filled_seq = seq
        for ch in combo:
            filled_seq = filled_seq.replace("?", ch, 1)
        return filled_seq

    def _get_possible_values(self, index: int, size: int):
        for i in range(index, self.length, size):
            yield self.text[i]

    def is_valid(self, size):
        for i in range(size):
            last_value = self.text[i]
            for value in self._get_possible_values(i + size, size):
                if value == QMARK:
                    continue
                elif last_value == QMARK:
                    last_value = value
                if value != last_value:
                    return False
        return True

    @property
    def min_sequence_length(self):
        if len(self._unique_letters) < 1:
            return 1
        else:
            min_size = len(self._unique_letters)
            max_size = self.length
            for size in range(min_size, max_size + 1):
                if self.is_valid(size):
                    return size


def part_one(input: str):
    ans = 0
    for line in input.strip().split("\n"):
        bar_code = BarCode(line.strip().strip("?"))
        ans += bar_code.min_sequence_length
    return ans


def part_two(input: str):
    long_input = input.strip().replace("\n", "").strip("?")
    bar_code = BarCode(long_input)
    return bar_code.min_sequence_length
