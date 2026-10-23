class Solution:
    def findMinFibonacciNumbers(self, k: int) -> int:
        fib=[1]*(100)
        for i in range(2,100):
            fib[i]=fib[i-1]+fib[i-2]
        count=0
        i=len(fib)-1
        while k>0:
            if fib[i]<=k:
                k-=fib[i]
                count+=1
            i-=1
        return count