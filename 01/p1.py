from itertools import islice
from typing import Iterable
from aocfw import SolutionBase, IParser
import math

from parser import Parser


class Solution(SolutionBase):

    bindings = {IParser: Parser}

    def solve(self, data: Iterable[int]) -> int:
        h = {}
        for d in data:
            h.setdefault(d, 0)
            h[d] += 1
        x = dict(sorted(h.items(), key=lambda item: item[1], reverse=True))
        n = [int(k) for k in list(x.keys())[:3]]
        return math.prod(n)

if __name__ == '__main__':
    Solution.run(source='input.txt')
