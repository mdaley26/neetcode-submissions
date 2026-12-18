class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        boxDict, rowDict, colDict = defaultdict(set), defaultdict(set), defaultdict(set)
        for row in range(len(board)):
            for col in range(len(board[row])):
                if board[row][col] == ".":
                    continue
                if board[row][col] in boxDict[(row//3, col//3)]:
                    return False
                boxDict[(row//3, col//3)].add(board[row][col])
                if board[row][col] in rowDict[row]:
                    return False
                rowDict[row].add(board[row][col])
                if board[row][col] in colDict[col]:
                    return False
                colDict[col].add(board[row][col])

        return True


        