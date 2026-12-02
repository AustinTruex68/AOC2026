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
            if h.get(d) is None:
                h[d] = 1
            else:
                h[d] += 1
        x = dict(sorted(h.items(), key=lambda item: item[1]))
        n = [int(k) for k in list(x.keys())[:3]]
        return math.prod(n)

if __name__ == '__main__':
    Solution.run(source='input.txt')
