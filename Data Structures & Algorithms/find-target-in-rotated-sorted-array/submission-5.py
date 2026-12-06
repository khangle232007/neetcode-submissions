class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            elif nums[mid] <= nums[right]:
                right = mid
        pivot = left

        #check the first half
        if pivot > 0 and nums[0] <= target <= nums[pivot - 1]:
            left, right = 0, pivot - 1
            while left <= right:
                mid = (right + left) // 2
                if target < nums[mid]:
                    right = mid - 1
                elif target > nums[mid]:
                    left = mid + 1
                elif target == nums[mid]:
                    return mid

        #check the second half
        elif nums[pivot] <= target <= nums[len(nums) - 1]:
            left, right = pivot, len(nums) - 1
            while left <= right:
                mid = (right + left) // 2
                if target < nums[mid]:
                    right = mid - 1
                elif target > nums[mid]:
                    left = mid + 1
                elif target == nums[mid]:
                    return mid
        
        return -1