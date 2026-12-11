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
            if len(f"{current}{num}") <= 4:
                cur = f"{current}{num}"
            else:
                # print("+++++++++++++++++++++++++++++++++++++")
                # print(f"to big, would have been {current}{num} setting to {current}")
                cur = current
        return cur

    def multi_btn(self, current, num):
        if len(f"{int(current) * int(num)}") <= 4:
            cur = int(current) * int(num)
        else:
            print("****************************************")
            print(num)
            print(f"to big would have been {int(current) * int(num)} setting to {current}")
            cur = current
        return cur

    def divide_btn(self, current, num):

        return int(current) // int(num)

    def replace_btn(self, current, num, to_num):
        return str(current).replace(num, to_num)

    def octal_btn(self, current):
        if len(f"{int(current):o}"):
            cur = f"{int(current):o}"
        else:
            cur = current
        return cur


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



    def solve(self, data: Iterable[int]) -> int:

        answer = set()
        instructions = next(data).split(" ")
        combos = [
            list(p)
            for r in range(len(instructions) + 1)
            for p in itertools.product(instructions, repeat=r)
        ]

        for c in combos:
            answer.add(int(self.microwave(c)))

        print(instructions)
        return sum(answer)



        # need to trim branches - every longer op can be gotten to by a smaller one so need to stop exploring branches

        # print(self.microwave(["[9]","[oct]","[bksp]"]))

if __name__ == '__main__':
    Solution.run(source='input.txt')
