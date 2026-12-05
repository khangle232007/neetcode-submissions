class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashing = defaultdict(int)
        result = []
        for num in nums:
            hashing[num] += 1

        bucket = [[] for i in range(len(nums) + 1)]
        
        for num, freq in hashing.items():
            bucket[freq].append(num)
        
        for i in range(len(bucket) - 1, -1, -1):
            for j in range(len(bucket[i])):
                result.append(bucket[i][j])
                if len(result) == k:
                    return result