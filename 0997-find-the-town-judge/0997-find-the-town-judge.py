class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        if len(trust)<n-1:
            return -1
        deg=[0]*(n+1)
        for u,v in trust:
            deg[u]-=1
            deg[v]+=1
        for i in range(1,n+1):
            if deg[i]==n-1:
                return i
        return -1