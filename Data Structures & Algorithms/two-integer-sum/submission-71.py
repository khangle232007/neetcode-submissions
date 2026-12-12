class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashing = {}
        for index, value in enumerate(nums):
            second_num = target - nums[index]
            if second_num in hashing:
                return [hashing[second_num], index]
            hashing[value] = index