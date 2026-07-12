class Solution:
    def groupThePeople(self, groupSizes: List[int]) -> List[List[int]]:
        #Method 1 (My First Solution)
        """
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
        """
        #Method 2 (Optimized Solution)
        d = {}
        res = []
        for i, s in enumerate(groupSizes):
            if s not in d:
                d[s] = []
            d[s].append(i)
            if len(d[s]) == s:
                res.append(d[s])
                d[s] = []
        return res