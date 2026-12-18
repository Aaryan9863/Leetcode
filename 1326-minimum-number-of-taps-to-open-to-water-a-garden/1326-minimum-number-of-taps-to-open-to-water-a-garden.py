class Solution:
    def minTaps(self, n: int, ranges: list[int]) -> int:
        iv=[]
        for i in range(n+1):
            l=max(0,i-ranges[i])
            r=min(n,i+ranges[i])
            iv.append((l,r))
        iv.sort()
        taps=0
        cur=0
        i=0
        while cur<n:
            best=cur
            while i<len(iv) and iv[i][0]<=cur:
                if iv[i][1]>best:
                    best=iv[i][1]
                i+=1
            if best==cur:
                return -1
            cur=best
            taps+=1
        return taps