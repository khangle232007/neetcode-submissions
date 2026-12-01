class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right = 0, 0 
        hashing = set()
        result = 0
        while right < len(s):
            while s[right] in hashing:
                hashing.remove(s[left])
                left += 1
            hashing.add(s[right])
            result = max(result, len(hashing))
            right += 1
        return result
