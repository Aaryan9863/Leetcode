class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        d={i:-1 for i in "abc"}
        ans=0
        for i in range(len(s)):
            d[s[i]]=i
            if d["a"]!=-1 and d["b"]!=-1 and d["c"]!=-1:
                ans=ans+min(d["a"],d["b"],d["c"])+1
        return ans