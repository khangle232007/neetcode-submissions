class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_table = Counter(s)
        t_table = Counter(t)

        if s_table == t_table:
            return True
        else:
            return False