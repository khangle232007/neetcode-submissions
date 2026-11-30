class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        hashing = {}
        for index, value in enumerate(nums):
            if value in hashing and index - hashing[value] <= k:
                return True
            hashing[value] = index
        return False