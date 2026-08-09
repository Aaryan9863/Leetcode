class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        seen=[]
        size=len(nums)
        for i in range(size-1,-1,-1):
            val=nums[i]
            lo,hi=0,len(seen)
            while lo<hi:
                mid=(lo+hi)//2
                if seen[mid]<val:
                    lo=mid+1
                else:
                    hi=mid
            nums[i]=lo
            seen.insert(lo,val)
        return nums