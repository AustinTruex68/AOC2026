from itertools import product
from math import ceil
from operator import indexOf
from typing import Iterable
from aocfw import SolutionBase, IParser
from parser import Parser
colors = ["r", "o", "y", "g", "b", "v"]

class Solution(SolutionBase):

    bindings = {IParser: Parser}


    def recurs_patt(self, code, c=1, potentials=None):
        if potentials is None:
            potentials = []
        if c > len(code):
            return potentials
        for i in range(0, len(code), c):
            cur_pat = code[i:i + c]
            n = cur_pat.count("?")
            # one color per "?" at every combo
            for combo in product(colors, repeat=n):
                fill = iter(combo)
                potentials.append(
                    "".join(next(fill) if ch == "?" else ch for ch in cur_pat)
                )
        return self.recurs_patt(code, c + 1, potentials)

    def solve(self, data: Iterable[int]) -> int:
        # rgbrgbrgbr = 3 (rgb, then it repeats)
        # ?rv = 2 (vr, then repeats)
        # o??v???y = 5 (ovyvo)
        # ??bg?v?? = 4 (bvbg)
        # ??b????? = 1 (b)
        # ???gr?rg

        a = 0
        for barcode in data:
            print(barcode)

            possibles = self.recurs_patt(barcode, 1)

            l = len(barcode)
            for possible in possibles:
                potential_pat = possible * ceil(len(barcode) / len(possible))

                temp = ""
                for idx, b in enumerate(barcode):
                    if b =="?":
                        temp += possible[idx % len(possible)]
                    else:
                        temp += b

                if temp == potential_pat[:len(barcode)]:
                    if len(possible) < l:
                        l = len(possible)
            a += l
        return a


if __name__ == '__main__':
    Solution.run(source='sample.txt')
