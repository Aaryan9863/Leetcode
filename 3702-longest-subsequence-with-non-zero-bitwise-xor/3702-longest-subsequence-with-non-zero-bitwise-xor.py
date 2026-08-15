class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        zero=0
        xor=0
        size=len(nums)
        for i in nums:
            if i==0:
                zero+=1
            xor^=i
        if xor!=0:
            return size
        elif xor==0 and zero!=size:
            return size-1
        else:
            return 0