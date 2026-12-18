class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r, curMin = 0, len(nums)-1, 1001
        while l <= r:
            mid = (l + r) // 2
            curMin = min(curMin, nums[mid])
            if nums[r] >= nums[l]:
                return min(curMin, nums[l])
            if nums[mid] >= nums[l]:
                l = mid + 1
            else:
                r = mid - 1
        
        return curMin