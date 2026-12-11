from typing import Iterable
from aocfw import SolutionBase, IParser
from parser import Parser


class Solution(SolutionBase):
    def __init__(self):
        self.tree_map = []

    bindings = {IParser: Parser}

    def search_row_for_trees(self, row):
        a = []
        for r, c, t in self.tree_map:
            if r == row and t == "t":
                a.append([r,c,t])
        return a

    def search_column_for_trees(self, col):
        a = []
        for r, c, t in self.tree_map:
            if c == col and t == "t":
                a.append([r,c,t])
        return a

    def solve(self, data: Iterable[int]) -> int:
        tree = "#"
        a = 0

        for row_idx, row in enumerate(data):
            for col_idx, ground in enumerate(row):
                if ground == tree:
                    self.tree_map.append((row_idx, col_idx, "t"))

        # to be easy, let's check a set of coords one by one and count the squares it creates
        for row, col, tree in self.tree_map:
            # does my row contain another tree at all?
            trees_on_current_row = self.search_row_for_trees(row)
            if len(trees_on_current_row) < 2:
                continue
            trees_on_current_row.remove([row, col, tree])

            trees_on_current_col = self.search_column_for_trees(col)
            trees_on_current_col.remove([row, col, tree])


            # i have the trees in my row, and my column. Do any of them intersect with another tree?
            for tree_on_current_row in trees_on_current_row:
                r, c, t = tree_on_current_row
                intersect = self.search_column_for_trees(c)
                # if we only got ourselves, no intersection
                if len(intersect) < 2:
                    continue

                for i_r, i_c, _t in intersect:
                    if (r,c,t) == (i_r, i_c, _t):
                        continue

                    d = self.search_row_for_trees(i_r)
                    for x in d:
                        if x in trees_on_current_col:
                            if abs(i_r - row) != abs(c - col):
                                continue
                            # but now I need to see if they all form a perfect square based off grid
                            a += 1

        print("****************************************")
        print(a/4)

if __name__ == '__main__':
    Solution.run(source='input.txt')
