class Solution:
    def getAncestors(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        adj=[[] for _ in range(n)]
        for u,v in edges:
            adj[u].append(v)
        ans=[[] for _ in range(n)]
        seen=[-1]*n
        for i in range(n):
            if not adj[i]:
                continue
            seen[i]=i
            q=[i]
            while q:
                nxt=[]
                for u in q:
                    for w in adj[u]:
                        if seen[w]!=i:
                            seen[w]=i
                            ans[w].append(i)
                            nxt.append(w)
                q=nxt
        return ans