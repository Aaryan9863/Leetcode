class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        hm={i:[] for i in range(1,n+1)}
        hm2={i:0 for i in range(1,n+1)}
        for u,v in trust:
            hm[u].append(v)
            hm2[v]+=1
        for i in hm:
            if hm2[i]==n-1 and len(hm[i])==0:
                return i
        return -1