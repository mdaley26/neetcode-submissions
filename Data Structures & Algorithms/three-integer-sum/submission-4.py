class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # nums.sort()
        # left right target
        # target = 0, left = 1, right = len(nums)-1
        # res = []
        # while target < len(nums):
            # if left >= right target += 1
        # while l < r
        # needed = target x -1
        # if left + right = needed: res.append([left, right, target]), 
        # else left + right > needed: r -= 1
        # else if left + right < needed: l += 1
        # 
        nums.sort()
        target, left, right, res = 0, 1, len(nums) - 1, []

        while target < len(nums)-2:
            if target > 0 and nums[target] == nums[target - 1]:
                target += 1
                left = target + 1
                right = len(nums) -1
                continue
            while left < right:
                if nums[left] + nums[right] == (nums[target] * -1):
                    res.append([nums[target], nums[left], nums[right]])
                    while left < right and nums[left] == nums[left+1]:
                        left += 1

                    while left < right and nums[right] == nums[right-1]:
                        right -= 1    
                    left += 1
                    right -= 1

                elif nums[left] + nums[right] > (nums[target] * -1):
                    right -= 1
                
                else:
                    left += 1
            target += 1
            left = target + 1
            right = len(nums) -1
        return res
        

        