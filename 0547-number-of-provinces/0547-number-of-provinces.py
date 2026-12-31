class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        visited=[False]*n
        ans=0
        for i in range(n):
            if not visited[i]:
                ans+=1
                visited[i]=True
                stack=[i]
                while stack:
                    u=stack.pop()
                    row=isConnected[u]
                    for j in range(n):
                        if row[j]==1 and not visited[j]:
                            visited[j]=True
                            stack.append(j)
        return ans