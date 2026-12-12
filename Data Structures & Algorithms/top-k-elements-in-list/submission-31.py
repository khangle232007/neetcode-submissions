class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashing = Counter(nums)
        result = []

        pocket = []
        for i in range(len(nums) + 1):
            pocket.append([])

        for num, freq in hashing.items():
            pocket[freq].append(num)
        for i in range(len(pocket) - 1, -1, -1):
            for j in range(len(pocket[i])):
                result.append(pocket[i][j])
                if len(result) == k:
                    return result