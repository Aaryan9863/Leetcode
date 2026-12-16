class Solution:
    def smallestValue(self, n: int) -> int:
        while True:
            nn,sm=n,0
            for i in range(2,nn+1):
                while nn%i==0:
                    nn//=i
                    sm+=i
            if sm==n:
                break
            n=sm
        return n