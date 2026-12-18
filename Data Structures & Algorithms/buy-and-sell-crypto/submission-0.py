class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        l, r = 0, 1
        
        # if left bigger than right move left up
        while r < len(prices):
            maxProfit = max(maxProfit, prices[r] - prices[l])
            if prices[l] > prices[r]:
                l = r
                r += 1
            else:
                r +=1
        return maxProfit
