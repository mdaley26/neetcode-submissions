class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r, curMax = 0, len(heights)-1, 0

        while l < r:
            curMax = max(min(heights[l], heights[r])*(r-l), curMax)
            if heights[r] == heights[l]:
                l += 1
            elif heights[r] > heights[l]:
                l += 1
            elif heights[l] > heights[r]:
                r -= 1
        return curMax
