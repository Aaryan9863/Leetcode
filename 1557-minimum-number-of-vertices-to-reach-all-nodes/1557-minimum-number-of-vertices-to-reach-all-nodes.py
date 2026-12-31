class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        has_in=[False]*n
        for u,v in edges:
            has_in[v]=True
        ans=[]
        for i in range(n):
            if not has_in[i]:
                ans.append(i)
        return ans