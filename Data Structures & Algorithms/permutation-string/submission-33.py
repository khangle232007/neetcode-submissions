class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        hashing_s1 = Counter(s1)
        
        left = 0 
        right = len(s1) - 1
        hashing_s2 = Counter(s2[left:right + 1])
        while right < len(s2) - 1:
            if hashing_s1 == hashing_s2:
                return True
            hashing_s2[s2[left]] -= 1
            left += 1
            right += 1
            hashing_s2[s2[right]] += 1 

        return hashing_s1 == hashing_s2
            
        
      
        
