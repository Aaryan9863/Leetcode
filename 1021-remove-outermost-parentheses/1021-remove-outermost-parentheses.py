class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        stack=[]
        ans=[]
        for i in s:
            if i=='(':
                if stack:
                    ans.append(i)
                stack.append(i)
            else:
                stack.pop()
                if stack:
                    ans.append(i)

        return ''.join(ans)