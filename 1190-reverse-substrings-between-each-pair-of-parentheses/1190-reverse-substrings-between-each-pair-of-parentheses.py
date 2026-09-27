class Solution:
    def reverseParentheses(self, s: str) -> str:
        #Brute Force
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