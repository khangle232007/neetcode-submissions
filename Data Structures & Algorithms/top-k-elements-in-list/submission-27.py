class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
          # use the frequency of each element as the index in the bucket array
        result = []
        freqMap = defaultdict(int)
        for num in nums:
            freqMap[num] += 1
        
        bucket = []
        for i in range(len(nums) + 1):
            bucket.append([])
        
        for number, freq in freqMap.items():
            bucket[freq].append(number)
        
        for i in range(len(bucket) - 1, -1, -1):
            for j in range(len(bucket[i])):
                result.append(bucket[i][j])
                if len(result) == k:
                    return result
        


