class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            "}": "{",
            ")": "(", 
            "]": "["
        }

        stack = []
        for i in range(len(s)):
            if s[i] in "{[(":
                stack.append(s[i])
            else:
                if not stack or stack[-1] != pairs[s[i]]:
                    return False
                else:
                    stack.pop()
        return not stack