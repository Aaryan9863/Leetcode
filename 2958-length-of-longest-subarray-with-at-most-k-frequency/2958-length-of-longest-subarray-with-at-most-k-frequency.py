class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        h={}
        i,j=0,0
        res=0
        sze=len(nums)
        while j<sze:
            h[nums[j]] = h.get(nums[j], 0) + 1
            while h[nums[j]] > k:
                h[nums[i]] -= 1
                i += 1
            res = max(res, j - i + 1)
            j+=1
        return res    


        