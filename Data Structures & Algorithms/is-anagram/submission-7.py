class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        table_s = defaultdict(int)
        table_t = defaultdict(int)

        for i in s:
            table_s[i] += 1
        for i in t:
            table_t[i] += 1
        if table_s == table_t:
            return True
        else:
            return False