class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        table_s = Counter(s)
        table_t = Counter(t)

        if table_s == table_t:
            return True
        return False
