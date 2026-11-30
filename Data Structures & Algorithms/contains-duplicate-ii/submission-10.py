class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        hashing = defaultdict(int)

        for index, value in enumerate(nums):
            if value in hashing and abs(index - hashing[value] <= k):
                return True
            hashing[value] += index
        return False