class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l,r = 0, 1
        best = 0
        while r < len(prices):
            profit = prices[r] - prices[l]
            if profit < 0:
                l = r
            else:
                best = max(best, profit)
                r += 1
        return best
