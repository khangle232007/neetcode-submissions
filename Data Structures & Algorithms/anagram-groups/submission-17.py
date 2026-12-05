class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashing = defaultdict(list)

        for word in strs:
            table = [0] * 26
            for char in word:
                table[ord(char) - ord("a")] += 1
            key = tuple(table)
            hashing[key].append(word)
        return list(hashing.values())
