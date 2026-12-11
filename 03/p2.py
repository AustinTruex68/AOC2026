from typing import Iterable
from aocfw import SolutionBase, IParser
from parser import Parser


class Solution(SolutionBase):
    def __init__(self):
        self.tree_map = []

    bindings = {IParser: Parser}


    def solve(self, data: Iterable[int]) -> int:
        tree = "#"
        a = 0
        for row_idx, row in enumerate(data):
            for col_idx, ground in enumerate(row):
                if ground == tree:
                    self.tree_map.append((row_idx, col_idx))

        for idx, coords in enumerate(self.tree_map):

            for next_tree in self.tree_map[idx + 1:]:
                x, y = coords
                px, py = next_tree

                dx = x - px
                dy = y - py

                #rotate
                new_dx, new_dy = dy, -dx
                print("COORDS", coords)
                print("NEXT", next_tree)
                l1 = (px + new_dx, py + new_dy)
                print(l1)

                if l1 in self.tree_map:
                    # also rotate from this point and check
                    nx, ny = next_tree
                    npx, npy = l1
                    ndx = nx - npx
                    ndy = ny - npy

                    newest_dx, newest_dy = ndy, -ndx
                    l2 =(npx + newest_dx, npy + newest_dy)
                    print(l2)
                    if l2 in self.tree_map:
                        print("SQUARE")
                        a += 1



        print(a/2)


if __name__ == '__main__':
    Solution.run(source='input.txt')
