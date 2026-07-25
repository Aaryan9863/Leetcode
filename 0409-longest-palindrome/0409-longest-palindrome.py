class Solution:
    def longestPalindrome(self, s: str) -> int:
        d={}
        maxodd=0
        ans=0
        odd=False
        for i in s:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in d:
            if d[i]%2==0:
                ans+=d[i]
            else:
                ans+=(d[i]//2)*2
                odd=True
        return ans+int(odd)