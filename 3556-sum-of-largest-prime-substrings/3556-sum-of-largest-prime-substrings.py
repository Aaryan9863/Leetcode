class Solution:
    def sumOfLargestPrimes(self, s: str) -> int:
        def is_prime(n):
            if n<2:
                return False
            if n==2:
                return True
            if n%2==0:
                return False
            for i in range(3,int(math.sqrt(n))+1,2):
                if n%i==0:
                    return False
            return True
        size=len(s)
        primes=set()
        for i in range(size):
            for j in range(i+1,size+1):
                val=int(s[i:j])
                if is_prime(val):
                    primes.add(val)
        return sum(sorted(primes)[-3:])