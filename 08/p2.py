from typing import Iterable
from aocfw import SolutionBase, IParser
from parser import Parser


class Solution(SolutionBase):

    bindings = {IParser: Parser}

    def triangulate(self, n):
        return n * (n + 1) // 2

    def solve(self, data: Iterable[int]) -> int:
        seed = next(data)
        seed_cnt = 1
        pw_s = 60 + 100000000000000
        pw_len = 8

        # the seed is built based off this.. so how do I project what is at index 1**60 : 8?
        # [{5, 1, 0}, {6, 2, 1}, {8, 3, 2}, {11, 4, 3}, {15, 5, 4}]

        # somehow gauss summing, and triangular numbers are involved to be able to project any given character

        # my password will be whatever is at 1**60 : 8

        # how does the seed building relate back to the seed string itself. I can somehow project the character..?







        #         Consider the initial string - no chunks.
        # a b c d e 				       []
        # ^
        #
        # The first chunk is 5, 1. that's index 5, length of 1
        #           v
        # a b c d e a				       [{5, 1}]
        #   ^ ^
        #
        # The next chunk is 6, 2. That's index 6, length of 2
        #             v v
        # a b c d e a c b                [{5, 1}, {6, 2}]
        #     ^ ^ ^
        #
        # This continues...
        # 	            v v v
        # a b c d e a c b e d c          [{5, 1}, {6, 2}, {8, 3}]
        #       ^ ^ ^ ^
        #
        #                       v v v v
        # a b c d e a c b e d c c a e d  [{5, 1}, {6, 2}, {8, 3}, {11, 4}]
        #         ^ ^ ^ ^ ^
        #
        #                               v v v v v
        # a b c d e a c b e d c c a e d e b c a e  [{5, 1, 0}, {6, 2, 1}, {8, 3, 2}, {11, 4, 3}, {15, 5, 4}]



if __name__ == '__main__':
    Solution.run(source='sample.txt')
