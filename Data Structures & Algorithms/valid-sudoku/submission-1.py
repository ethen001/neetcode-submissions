class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            seen = set()
            for j in range(9):
                value = board[i][j]
                if value == '.':
                    continue
                if value in seen:
                    return False
                else:
                    seen.add(value)
        for i in range(9):
            seen = set()
            for j in range(9):
                value = board[j][i]
                if value == '.':
                    continue
                if value in seen:
                    return False
                else:
                    seen.add(value)
        for square in range(9):
            seen = set()
            for i in range(3):
                for j in range(3):
                    row = (square // 3) * 3 + i
                    col = (square % 3) * 3 + j
                    value = board[row][col]
                    if value == '.':
                        continue
                    if value in seen:
                        return False
                    else:
                        seen.add(value)
        return True
