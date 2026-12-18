class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        cand = r + 1
        while l <= r:
            mid = (l + r) // 2
            sum = 0
            for bs in piles:
                sum += (bs // mid)
                if (bs % mid) > 0:
                    sum += 1
            if sum > h:
                l = mid + 1
            if sum < h or sum == h: 
                r = mid - 1
            if mid < cand and sum <= h:
                cand = mid
        return cand
                    
        