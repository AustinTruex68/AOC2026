from typing import Iterable
from aocfw import SolutionBase, IParser
from parser import Parser


class Solution(SolutionBase):

    bindings = {IParser: Parser}

    def solve(self, data: Iterable[int]) -> int:
        a = ""
        m = {"r": 0, "v": 0, "b": 0, "g": 0, "y": 0, "o": 0}
        for d in data:
            for instruction in d:
                m[instruction] += 1

        for k in m:
            if m[k] > 0:
                for i in range(m[k]):
                    a = f"{a}{k}"

        return a

if __name__ == '__main__':
    Solution.run(source='input.txt')
