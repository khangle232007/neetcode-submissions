class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left, right = 0, 0
        result = 0
        while right < len(prices):
            if prices[right] >= prices[left]:
                revenue = prices[right] - prices[left]
                result = max(result, revenue)
                right += 1
            else:
                left = right
                right += 1
        return result