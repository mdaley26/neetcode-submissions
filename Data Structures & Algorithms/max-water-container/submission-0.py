class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # distance * min height = area
        # l, r = 0, len(heights) - 1
    
        # we want to move left if we know there is a bar to the right that will return a greater area
        # we want to move right if we not there is a bar to the left that will return a greater area
        
        # if we have right pointer and left pointer is smaller, we can move left pointer in and check if any max area is greater than current

        # if we have left pointer and right pointer is smaller, we can move right pointer in and check if any max area is greater than current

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
