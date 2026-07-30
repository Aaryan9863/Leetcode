class Solution:
    def filterOccupiedIntervals(self, occupiedIntervals: List[List[int]], freeStart: int, freeEnd: int) -> List[List[int]]:
        occupiedIntervals.sort(key=lambda x:x[0])
        ans=[]
        start,end=occupiedIntervals[0]
        for i in occupiedIntervals:
            if end<i[0]-1:
                ans.append([start,end])
                start=i[0]
                end=i[1]
            else:
                if i[1]>end:
                    end=i[1]
        ans.append([start,end])
        res=[]
        for s,e in ans:
            if e<freeStart or s>freeEnd:
                res.append([s,e])
            else:
                if s<freeStart:
                    res.append([s,freeStart-1])
                if e>freeEnd:
                    res.append([freeEnd+1,e])
        return res