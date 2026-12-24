class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        max_profit = 0

        for r in range(1, len(prices)):
            # Determine whether to change the buying day
            if prices[r] < prices[l]:
                l = r

            # Calculate potential profit
            profit = prices[r] - prices[l]

            # Update maximum profit
            max_profit = max(max_profit, profit)

        return max_profit
        