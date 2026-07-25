class Solution:
    def longestPalindrome(self, s: str) -> int:
        d={}
        maxodd=0
        ans=0
        odd=False
        for i in s:
            d[i] = d.get(i,0)+1
        for i in d:
            if d[i]%2==0:
                ans+=d[i]
            else:
                ans+=d[i]-1
                odd=True
        return ans+int(odd)