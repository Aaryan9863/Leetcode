class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        # Simple DP (Will Give TLE)
        """
        size = len(profit)
        arr = [[] for i in range(size)]
        for i in range(size):
            arr[i].append(startTime[i])
            arr[i].append(endTime[i])
            arr[i].append(profit[i])
        arr.sort(key=lambda x: x[0])
        memo = {}
        def solve(i, prev):
            if i == size:
                return 0
            if (i, prev) in memo:
                return memo[(i, prev)]
            maxpft = 0
            for j in range(i, size):
                if prev <= arr[j][0]:
                    res = arr[j][2] + solve(j + 1, arr[j][1])
                    maxpft = max(maxpft, res)
            memo[(i, prev)] = maxpft
            return maxpft
        return solve(0, -1)
        """
        #DP + Binary Search
        size=len(startTime)
        arr=[]
        for i in range(size):
            arr.append([])
            arr[i].append(startTime[i])
            arr[i].append(endTime[i])
            arr[i].append(profit[i])
        arr.sort(key=lambda x: x[0])
        memo={}
        def solve(i):
            if i==size:
                return 0
            if i in memo:
                return memo[i]
            maxpft=0
            low=i
            high=size-1
            nxtidx=size
            endtime = arr[i][1]
            while low<=high:
                mid=high+(low-high)//2
                if endtime<=arr[mid][0]:
                    nxtidx=mid
                    high=mid-1
                else:
                    low=mid+1
            if nxtidx<=size:
                notskip=arr[i][2]+solve(nxtidx)
                maxpft=max(maxpft,notskip)
            skip=solve(i+1)
            maxpft=max(maxpft,skip)
            memo[i]=maxpft
            return maxpft
        return solve(0)