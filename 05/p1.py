from typing import Iterable
from aocfw import SolutionBase, IParser
from parser import Parser
import itertools


class Solution(SolutionBase):

    bindings = {IParser: Parser}

    def __init__(self):
        self.possible_button_combos = []

    def append_btn(self, current, num):
        if current == 0:
            cur = num
        else:
            cur = f"{current}{num}"
        return cur

    def multi_btn(self, current, num):
        return int(current) * int(num)

    def divide_btn(self, current, num):
        return int(current) // int(num)

    def replace_btn(self, current, num, to_num):
        return str(current).replace(num, to_num)

    def octal_btn(self, current):
        return f"{int(current):o}"

    def bksp_btn(self, current):
        return str(current)[:-1] or "0"

    def microwave(self, instructions: list) -> int:
        cur = 0
        for instruction in instructions:
            n = list(instruction)[1:-1]
            # is an append inst
            if len(n) == 1:
                cur = self.append_btn(cur, n[0])
            elif len(n) == 2:
                if n[0] == "*":
                    cur = self.multi_btn(cur, n[1])
                if n[0] == "/":
                    cur = self.divide_btn(cur, n[1])
            elif instruction == "[bksp]":
                cur = self.bksp_btn(cur)
            elif instruction == "[oct]":
                cur = self.octal_btn(cur)
            else:
                cur = self.replace_btn(cur, n[0], n[3])

        return cur


    def collect_possible_button_combos(self):
        ...


    def solve(self, data: Iterable[int]) -> int:

        answer = set()
        instructions = next(data).split(" ")
        combos = [
            list(p)
            for r in range(1, 4)
            for p in itertools.product(instructions, repeat=r)
        ]

        for c in combos:
            answer.add(int(self.microwave(c)))

        print(answer)
        return sum(answer)

        # print(self.microwave(["[9]","[oct]","[bksp]"]))

if __name__ == '__main__':
    Solution.run(source='input.txt')
