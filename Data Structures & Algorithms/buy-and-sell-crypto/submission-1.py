class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0 
        r = 1
        best = 0 
        while r<len(prices):
            dif = prices[r] - prices[l]
            if dif > 0:
                best = max(dif, best)
            else:
                l = r
            r += 1
        return best