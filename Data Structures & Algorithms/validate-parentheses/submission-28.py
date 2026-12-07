class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            "}": "{",
            ")": "(",
            "]": "["
        }
        stack = []
        for i in range(len(s)):
            if s[i] in "({[":
                stack.append(s[i])
            else:
                if not stack:
                    return False
                elif pairs[s[i]] == stack[-1]:
                    stack.pop()
                else:
                    return False
        if stack:
            return False
        else:
            return True