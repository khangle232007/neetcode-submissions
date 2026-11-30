class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        result = float('inf')
        left, right = 0, 0

        total = 0

        while right < len(nums):
            total += nums[right]
            while total >= target:
                result = min(result, right - left + 1)
                total -= nums[left]
                left += 1
            right += 1
        if result == float('inf'):
            return 0
        else:
            return result