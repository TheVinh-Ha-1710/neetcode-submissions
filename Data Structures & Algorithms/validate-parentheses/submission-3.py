class Solution:
    def isValid(self, s: str) -> bool:
        paran = {
            "(": ")",
            "{": "}",
            "[": "]"
        }

        stack = []

        for c in s:
            if c in paran:
                stack.append(c)
            else: 
                if not stack or paran[stack.pop()] != c:
                    return False

        return not stack
        