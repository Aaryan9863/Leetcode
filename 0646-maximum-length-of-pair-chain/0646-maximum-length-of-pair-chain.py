class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:
        pairs.sort(key=lambda x:x[1])
        ans=0
        size=len(pairs)
        last=pairs[0]
        for i in range(1,size):
            if last[1]<pairs[i][0]:
                last=pairs[i]
                ans+=1
        return ans+1