class Solution:
    def countNumbersWithUniqueDigits(self, n: int) -> int:
        if n==0:
            return 1
        arr=[1,1,2,6,24,120,720,5040,40320,362880]
        ans=10
        for i in range(2,n+1):
            ans=ans+ (arr[9]*9)//(arr[10-i])
        return ans