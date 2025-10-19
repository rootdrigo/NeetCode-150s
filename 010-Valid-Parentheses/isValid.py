class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            ")":"(",
            "}":"{",
            "]":"["
        }
        for c in s:
            if c in pairs.values():
                stack.append(c)
            if c in pairs.keys():
                if len(stack) == 0 or pairs[c] != stack[-1]:
                    return False
                else:
                    stack.pop()
        return len(stack) == 0
