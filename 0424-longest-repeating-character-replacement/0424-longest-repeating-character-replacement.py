class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l,r=0,0
        ans=0
        size=len(s)
        maxfreq=0
        ht={i:0 for i in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"}
        while r<size:
            ht[s[r]]+=1
            maxfreq=max(maxfreq,ht[s[r]])
            while (r-l+1) - (maxfreq) >k:
                ht[s[l]]-=1
                l+=1
                maxfreq=0
                for i in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                    maxfreq=max(maxfreq,ht[i])
            ans=max(ans,r-l+1)
            r+=1
        return ans

