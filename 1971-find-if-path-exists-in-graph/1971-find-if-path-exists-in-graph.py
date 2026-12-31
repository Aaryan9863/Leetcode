class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        if source==destination:
            return True
        hm={i:[] for i in range(0,n)}
        for u,v in edges:
            hm[u].append(v)
            hm[v].append(u)
        stack=[source]
        visited=[False]*(n)
        while stack:
            u=stack.pop()
            visited[u]=True
            for i in hm[u]:
                if i==destination:
                    return True
                if not visited[i]:
                    visited[i]=True
                    stack.append(i)
        return False