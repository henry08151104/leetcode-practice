class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_value = prices[0]
        best_value = 0
        for i in range(1, len(prices)):
            if prices[i] < min_value:
                min_value = prices[i]
            else:
                best_value = max(best_value, prices[i] - min_value)
        return best_value
