class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        #Sliding Window (Majduri wala question)
        def get_prime_factors(n):
            factors=set()
            while n%2==0:
                factors.add(2)
                n//=2
            divisor=3
            while divisor*divisor<=n:
                while n%divisor==0:
                    factors.add(divisor)
                    n//=divisor
                divisor+=2
            if n>1:
                factors.add(n)
            return factors
        factors_list=[get_prime_factors(x) for x in nums]
        freq={}
        left=0
        max_len=0
        for right in range(len(nums)):
            for p in factors_list[right]:
                freq[p]=freq.get(p,0)+1
            while len(freq)>k:
                for p in factors_list[left]:
                    freq[p]-=1
                    if freq[p]==0:
                        del freq[p]
                left+=1
            max_len=max(max_len,right-left+1)
        return max_len