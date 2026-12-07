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

    def _combinations(self, missing: set, size: int):
        required_letters = self._unique_letters

        for extra in combinations_with_replacement(
            required_letters, size - len(missing)
        ):
            combo = []
            combo.extend(required_letters)
            combo.extend(extra)
            yield from permutations(combo)

    def _check_seq(self, size: int):
        seq = self.text[:size]
        # print("seq", seq)
        seq_set = set(seq)
        missing = self._unique_letters - seq_set

        if QMARK in seq:
            qmark_count = seq.count(QMARK)
            if qmark_count < len(missing):
                return False
            else:
                for combo in self._combinations(missing, qmark_count):
                    filled_seq = self._replace_qmarks(seq, combo)
                    if self._is_seq_valid(filled_seq):
                        return True
                return False
        else:
            return self._is_seq_valid(seq)

    @property
    def min_sequence_length(self):
        if len(self._unique_letters - {"?"}) <= 1:
            return 1
        else:
            for size in range(len(self._unique_letters), self.length):
                if self._check_seq(size):
                    return size
            return self.length


def part_one(input: str):
    ans = 0
    for line in input.strip().split("\n"):
        bar_code = BarCode(line.strip().strip("?"))
        ans += bar_code.min_sequence_length
    return ans


def part_two(input: str):
    return "-"
