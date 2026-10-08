class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        stack=[0]
        for i in s:
            if i==")":
                v=stack.pop()
                stack[-1]+=max(2*v,1)
            else:
                stack.append(0)
        return stack[0]