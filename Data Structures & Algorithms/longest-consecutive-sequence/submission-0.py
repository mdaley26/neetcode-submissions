class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums, longest = set(nums), 0
        for val in nums:
            if val-1 in nums: continue
            seqLength = 1
            while val+1 in nums:
                val += 1
                seqLength += 1
            longest = max(seqLength, longest)

        return longest
