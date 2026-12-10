class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for i in s:
            if i in '({[':
                stack.append(i)
            elif i in ')}]':
                if not stack:  # fix: check before accessing stack[-1]
                    return False
                if (i == ')' and stack[-1] != '(') or (i == '}' and stack[-1] != '{') or(i == ']' and stack[-1] != '['):
                    return False
                stack.pop()
            else:
                return False  # optional: handle unexpected characters

        return len(stack) == 0