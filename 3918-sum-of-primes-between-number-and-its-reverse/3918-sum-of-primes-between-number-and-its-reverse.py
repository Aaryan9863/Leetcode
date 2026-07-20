class Solution:
    def sumOfPrimesInRange(self, n: int) -> int:
        ans=0
        def is_prime(n):
            if n<=1:
                return False
            for i in range(2,int(n**(.5)) +1):
                if n%i==0:
                    return False
            return True
        revn=int(str(n)[::-1])
        for i in range(min(revn,n),max(revn,n)+1):
            if is_prime(i):
                ans+=i
        return ans