class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # sliding window problem
        #we must iterate through every sell
        # to max profit we need smallest buy and biggest sell

        min_buy = prices[0]
        max_profit = 0

        for sell in prices:
            max_profit = max(max_profit, sell - min_buy)
            min_buy = min(min_buy, sell)
        return max_profit
