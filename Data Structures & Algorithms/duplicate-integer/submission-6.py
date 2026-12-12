class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashing = set()
        for num in nums:
            if num in hashing:
                return True
            hashing.add(num)
        return False