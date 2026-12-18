class Solution:
    def trap(self, height: List[int]) -> int:
        left, right, leftMax, rightMax, curWater = 0, len(height) - 1, 0, 0, 0

        while left < right:
            leftMax = max(height[left], leftMax)
            rightMax = max(height[right], rightMax)
            
            if height[right] >= height[left]:
                curWater += leftMax - height[left]
                left += 1
            
            else:
                curWater += rightMax - height[right]
                right -= 1

        return curWater
        