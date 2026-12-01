class Solution:
    def findMin(self, nums: List[int]) -> int:
        result = float('inf')
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (right + left) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            elif nums[mid] < nums[right]:
                result = min(result, nums[mid])
                right = mid
        return nums[left]
    