class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        boxDict, rowDict, colDict = defaultdict(set), defaultdict(set), defaultdict(set)
        for row in range(len(board)):
            for col in range(len(board[row])):
                if board[row][col] == ".":
                    continue
                if board[row][col] in (boxDict[(row//3, col//3)] or rowDict[row] or colDict[col]):
                    return False
                boxDict[(row//3, col//3)].add(board[row][col])
                rowDict[row].add(board[row][col])
                colDict[col].add(board[row][col])

        return True


        