class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        hm={}
        l,r=0,0
        ans=1
        size=len(s)
        while r<size:
            if s[r] not in hm:
                hm[s[r]]=1
            else:
                hm[s[r]]+=1
            while hm[s[r]]>2:
                hm[s[l]]-=1
                l+=1
            ans=max(ans,r-l+1)
            r+=1
        return ans