class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        hm={}
        ans=set()
        size=len(nums)
        for i in nums:
            if i not in hm:
                hm[i]=1
            else:
                hm[i]+=1
            if hm[i]>size//3:
                ans.add(i)
        return list(ans)