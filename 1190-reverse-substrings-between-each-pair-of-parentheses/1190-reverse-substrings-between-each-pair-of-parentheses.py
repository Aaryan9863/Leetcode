class Solution:
    def reverseParentheses(self, s: str) -> str:
        #Brute Force
        """
        cnt=0
        size=len(s)
        for i in s:
            if i=="(":
                cnt+=1
        while cnt:
            i=0
            while i<size:
                if s[i]=="(":
                    l=i
                elif s[i]==")":
                    r=i
                    break
                i+=1
            size-=2
            s=s[:l]+s[l+1:r][::-1]+s[r+1:]
            cnt-=1
        return s
        """
        #Using Stack
        stack=[""]
        for char in s:
            if char=="(":
                stack.append("")
            elif char==")":
                reversed_sub=stack.pop()[::-1]
                stack[-1]+=reversed_sub
            else:
                stack[-1]+=char
        return stack[0]