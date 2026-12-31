class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        g=[[] for _ in range(n)]
        for u,v in connections:
            g[u].append((v,1))
            g[v].append((u,0))
        visited=[False]*n
        visited[0]=True
        stack=[0]
        ans=0
        while stack:
            u=stack.pop()
            for v,cost in g[u]:
                if not visited[v]:
                    visited[v]=True
                    ans+=cost
                    stack.append(v)
        return ans