class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # convert nums to set then loop through array to check num + 1 in hashing or not
        hashing = set(nums)
        result = 0
        
        for num in hashing:
            if num - 1 not in hashing:
                length = 1
                while num + 1 in hashing:
                    length += 1
                    num += 1
                result = max(result, length)
        return result