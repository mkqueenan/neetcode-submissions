from collections import defaultdict
class Solution:
    def determineIfDupe(self, d, pair) -> bool: # tuple(str(identifier), str(value))
        group, digit = pair
        if digit in d[group]:
            return True
        else:
            d[group].add(digit)
            return False
    def generateKeys(self, cell) -> List[tuple]:
        lst = []
        lst.append(("row+" + str(cell["row"]), cell["value"]))
        lst.append(("col+" + str(cell["col"]), cell["value"]))
        key = "grid+" + str(cell["row"] // 3) + "," + str(cell["col"] // 3)
        lst.append((key, cell["value"]))
        return lst
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        d = defaultdict(set)
        for r_idx, row in enumerate(board):
            for c_idx, col in enumerate(row):
                if board[r_idx][c_idx] == ".": continue
                else:
                    cell = {}
                    cell["row"] = r_idx
                    cell["col"] = c_idx
                    cell["value"] = board[r_idx][c_idx]
                    keys = self.generateKeys(cell)
                    for key in keys:
                        if self.determineIfDupe(d, key): return False
        return True