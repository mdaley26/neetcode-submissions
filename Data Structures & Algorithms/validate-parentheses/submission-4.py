class Solution:
    def isValid(self, s: str) -> bool:
        # append to stack
        # pop if stack[-1] is match

        stack = []
        for par in s:
            stack.append(par)
            if len(stack) > 1:
                if (par == ')' and stack[-2] == '(') or (par == ']' and stack[-2] == '[') or (par == '}' and stack[-2] == '{'):
                    stack.pop()
                    stack.pop()
            elif len(stack) == 0:
                if par == ')' or par == ']' or par == '}':
                    return False
        print(stack)
        return len(stack) == 0