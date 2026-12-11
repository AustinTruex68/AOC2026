from typing import Iterable
from aocfw import SolutionBase, IParser
from parser import Parser


class Solution(SolutionBase):

    bindings = {IParser: Parser}

    def solve(self, data: Iterable[int]) -> int:
        seed = next(data)
        seed_cnt = 1
        pw_s = 1402
        pw_len = 16
        for i in range(pw_s + pw_len):
            t = seed[i : i + seed_cnt][::-1]
            seed_cnt += 1
            seed = f"{seed}{t}"
            if len(seed) >= pw_len + pw_s:
               break
        print(seed[pw_s -1: pw_len + pw_s - 1])

if __name__ == '__main__':
    Solution.run(source='input.txt')
