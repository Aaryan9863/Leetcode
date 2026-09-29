class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        res=[]
        while nums:
            t=sorted(set(nums))
            res.extend(t)
            while nums and t:
                nums.remove(t[-1])
                t.pop()
        return res