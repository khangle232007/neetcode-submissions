class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        table_s = defaultdict(int)
        for char in s:
            table_s[char] += 1
        
        table_t = defaultdict(int)
        for char in t:
            table_t[char] += 1
        
        if table_s == table_t:
            return True
        else:
            return False