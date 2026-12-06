class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_hashing = Counter(s1)
        
        left = 0
        right = len(s1) - 1
        s2_hashing = Counter(s2[left:right + 1])
        while right < len(s2):
            if s1_hashing == s2_hashing:
                return True
            s2_hashing[s2[left]] -= 1
            left += 1
            right += 1
            if right < len(s2):
                s2_hashing[s2[right]] += 1
        return False