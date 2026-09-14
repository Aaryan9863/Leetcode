class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        size1,size2=len(word1),len(word2)
        dp={}
        def solve(i,j):
            if i>=size1 or j>=size2:
                return 0
            if (i,j) in dp:
                return dp[(i,j)]
            elif word1[i]==word2[j]:
                dp[(i,j)]=1+solve(i+1,j+1)
            else:
                dp[(i,j)]=max(solve(i+1,j),solve(i,j+1))
            return dp[(i,j)]
        ans=solve(0,0)
        return size1+size2-2*ans
