class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack, maxArea = [], 0
        for i in range(len(heights)):
            start = i
            while stack and heights[i] < stack[-1][0]:
                maxArea = max(((i - stack[-1][1])*stack[-1][0]), maxArea)
                start = stack[-1][1]
                stack.pop()
            stack.append((heights[i], start))
        
        while stack:
            maxArea = max(((len(heights) - stack[-1][1])*stack[-1][0]), maxArea)
            stack.pop()
        
        return maxArea
            

