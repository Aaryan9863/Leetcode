class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        def digitsum(n,i):
            res=0
            while n:
                res+=n%10
                n//=10
            return res==i
        for i in range(len(nums)):
            if digitsum(nums[i],i):
                return i
        return -1