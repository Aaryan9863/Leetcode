class Solution:
    def countPrimeSetBits(self, left: int, right: int) -> int:
        s={2,3,5,7,11,13,17,19,23,29,31}
        ans,cnt=0,0
        for i in range(left,right+1):
            n=i
            cnt=0
            while n!=0:
                cnt+=1
                n=n&(n-1)
            if cnt in s:
                ans+=1
        return ans