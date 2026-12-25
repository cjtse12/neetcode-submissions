class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # sliding window problem
        # move the buy up if the buy is less than the current buy
        max_p = 0
        buy = prices[0]

        for sell in prices:
            buy = min(buy, sell)
            max_p = max(max_p, sell - buy)
        return max_p
