class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for p in s:
            if p in ['(', '[', '{']:
                stack.append(p)
            else:
                if not stack:
                    return False

                if p == ')' and stack[-1] == '(':
                    stack.pop()
                elif p == ']' and stack[-1] == '[':
                    stack.pop()
                elif p == '}' and stack[-1] == '{':
                    stack.pop()
                else:
                    return False

        return True if len(stack) == 0 else False