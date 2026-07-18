class Solution:
    def nextGreaterElement(self, n: int) -> int:
        nums=[]
        res=0
        while n!=0:
            nums.append(n%10)
            n=n//10
        nums=nums[::-1]
        n = len(nums)
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i >= 0:
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        if i!=-1:
            nums[i + 1:] = reversed(nums[i + 1:])
        else:
            return -1
        for i in nums:
            res=res*10 + i
        if res <= 2**31 - 1 :
            return res
        else:
            return -1