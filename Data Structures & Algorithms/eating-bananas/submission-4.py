import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        while left <= right:
            mid = (left + right) // 2
            total_hour = 0
            for num in piles:
                total_hour += math.ceil(num / mid)
            if total_hour > h:
                left = mid + 1
            else:
                result = mid
                right = mid - 1
        return result
