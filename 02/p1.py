from typing import Iterable
from aocfw import SolutionBase, IParser
from parser import Parser


class Solution(SolutionBase):

    bindings = {IParser: Parser}

    def solve(self, data: Iterable[int]) -> int:
        l = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
        a = []
        prev = 1
        for d in data:
            for instruction in d:
                dis = l[instruction] - prev
                if dis == 0:
                    dis = 6
                if dis < 0:
                    dis = dis + 6
                prev = l[instruction]
                a.append(dis)
        return sum(a)

if __name__ == '__main__':
    Solution.run(source='input.txt')
