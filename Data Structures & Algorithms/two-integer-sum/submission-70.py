class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashing = {}

        for i in range(len(nums)):
            second_num = target - nums[i]
            if second_num in hashing:
                return [hashing[second_num], i]
            hashing[nums[i]] = i