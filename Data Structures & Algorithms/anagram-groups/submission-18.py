class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashing = defaultdict(list)
        for word in strs:
            table = [0] * 26
            for char in word:
                table[ord(char) - ord("a")] += 1
            table = tuple(table)
            hashing[table].append(word)
        return list(hashing.values())