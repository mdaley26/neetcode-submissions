class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        numRows = len(matrix)
        numCols = len(matrix[0])
        l, r = 0, (numRows * numCols) - 1
        while l <= r:
            mid = (l + r) // 2
            midRow = mid // numCols
            midCol = mid % numCols
            midNum = matrix[midRow][midCol]
            if midNum == target:
                return True
            if midNum > target:
                r = mid-1
            if midNum < target:
                l = mid+1
        return False

        
        