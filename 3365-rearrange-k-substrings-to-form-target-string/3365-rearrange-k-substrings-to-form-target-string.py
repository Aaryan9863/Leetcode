class Solution:
    def isPossibleToRearrange(self, s: str, t: str, k: int) -> bool:
        d=defaultdict(int)
        n=len(s)//k
        for i in range(0,len(s),n):
            d[s[i:i+n]]+=1
        for i in range(0,len(t),n):
            if t[i:i+n] in d:
                d[t[i:i+n]]-=1
                if d[t[i:i+n]]==0:
                    del d[t[i:i+n]]
            else:
                return False
        return True