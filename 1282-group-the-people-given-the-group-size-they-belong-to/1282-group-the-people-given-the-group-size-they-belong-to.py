class Solution:
    def groupThePeople(self, groupSizes: List[int]) -> List[List[int]]:
        hm=[[] for i in range(max(groupSizes)+1)]
        ans=[]
        for i in range(len(groupSizes)):
            hm[groupSizes[i]].append(i)
        for i in range(1,max(groupSizes)+1):
            j=0
            while j < len(hm[i]):
                ans.append(hm[i][j : j + i])
                j += i
        return ans