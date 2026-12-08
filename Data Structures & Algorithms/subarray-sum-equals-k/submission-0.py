class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hashing = {0: 1}

        total = 0 
        result = 0 
        for num in nums:
            total += num
            diff = total - k
            
            if diff in hashing:
                result += hashing[diff]
            if total in hashing:
                hashing[total] += 1
            else:
                hashing[total] = 1
        return result