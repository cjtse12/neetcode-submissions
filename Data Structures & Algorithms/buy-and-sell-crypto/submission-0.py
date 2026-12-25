class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # two pointer algorithim
        # first pointer at 0 
        # second pointer at 1
        # We want the first pointer to be the lowest number in the list while l<r
        # we want the second pointer to be the highest number in the list ewhile l<r

        #Compare the current number to the next number pointer. 

        maxp = 0
        minbuy = prices[0]
        
        for sell in prices:
            maxp = max(maxp, sell - minbuy)
            minbuy = min(minbuy, sell)
        return maxp
            
