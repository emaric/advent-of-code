import math
import re
from itertools import product


class Button:
    def press(self, current_value: int) -> int:
        raise NotImplementedError()

    def _to_str(self, value: int) -> str:
        return str(value)


class BkspButton(Button):
    def press(self, current_value: int) -> int:
        new_val = "".join(self._to_str(current_value)[:-1])
        if len(new_val) <= 0:
            return 0
        return int(new_val)


class OctButton(Button):
    def press(self, current_value: int) -> int:
        return int(oct(current_value).removeprefix("0o"))


class ReplaceButton(Button):
    A: int
    B: int

    def __init__(self, a: int, b: int):
        self.A = a
        self.B = b

    def press(self, current_value: int) -> int:
        new_str = str(current_value).replace(str(self.A), self.B)
        return int(new_str)


class DivButton(Button):
    A: int

    def __init__(self, a: int):
        self.A = a

    def press(self, current_value: int) -> int:
        return math.floor(current_value / self.A)


class MultButton(Button):
    A: int

    def __init__(self, a: int):
        self.A = a

    def press(self, current_value: int) -> int:
        return current_value * self.A


class AppendButton(Button):
    A: int

    def __init__(self, a: int):
        self.A = a

    def press(self, current_value: int) -> int:
        if current_value == 0:
            return self.A
        else:
            new_str = f"{self._to_str(current_value)}{self.A}"
            return int(new_str)


class Microwave:
    def __init__(self, buttons_str):
        self.buttons = []
        for bs in buttons_str:
            if bs == "[bksp]":
                self.buttons.append(BkspButton())
            elif bs == "[oct]":
                self.buttons.append(OctButton())
            else:
                replace_button_match = re.search(r"\[(\d+)->(\d+)\]", bs)
                div_button_match = re.search(r"\[\/(\d+)\]", bs)
                mult_button_match = re.search(r"\[\*(\d+)\]", bs)
                append_button_match = re.search(r"\[(\d+)\]", bs)

                if replace_button_match:
                    self.buttons.append(
                        ReplaceButton(
                            replace_button_match.group(1), replace_button_match.group(2)
                        )
                    )
                elif div_button_match:
                    self.buttons.append(DivButton(int(div_button_match.group(1))))
                elif mult_button_match:
                    self.buttons.append(MultButton(int(mult_button_match.group(1))))
                else:
                    self.buttons.append(AppendButton(int(append_button_match.group(1))))


def part_one(input: str):
    buttons_str = input.split(" ")
    microwave = Microwave(buttons_str)
    button_count = len(buttons_str)

    values = set()
    for s in range(1, 4):
        for prod in product([_ for _ in range(button_count)], repeat=s):
            value = 0
            for i in prod:
                value = microwave.buttons[i].press(value)
            values.add(value)

    return sum(values)


def part_two(input: str):
    return "-"
