class Solution:
    def sumGame(self, num: str) -> bool:
        n=len(num)
        half=n//2
        lsum,rsum=0,0
        lq,rq=0,0
        for i in range(n):
            if i<half:
                if num[i]=='?':
                    lq+=1
                else:
                    lsum+=int(num[i])
            else:
                if num[i]=='?':
                    rq+=1
                else:
                    rsum+=int(num[i])
        if (lq+rq)%2==1:
            return True
        return (lsum-rsum)*2 != 9*(rq-lq)