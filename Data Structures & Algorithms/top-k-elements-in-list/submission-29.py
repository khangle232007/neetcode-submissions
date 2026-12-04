class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashing = defaultdict(int)
        result = []
        for num in nums:
            hashing[num] += 1

        table = []
        for i in range(len(nums) + 1):
            table.append([])

        for num, freq in hashing.items():
            table[freq].append(num)
        
        for i in range(len(table) - 1, -1, -1):
            for j in range(len(table[i])):
                result.append(table[i][j])
                if len(result) == k:
                    return result