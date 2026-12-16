class Solution:
    def countPairs(self,nums:list[int],d:int)->int:
        def dig_sum(n):
            val=0
            while n:
                val+=n%10
                n//=10
            return val
        """
        size=len(nums)
        hm={}
        for i in range(size):
            nums[i]=dig_sum(nums[i])
            if nums[i] not in hm:
                hm[nums[i]]=[]
            hm[nums[i]].append(i)
        ans=0
        for i in range(size):
            arr=hm[nums[i]]
            target=max(i+1,i+d)
            lo,hi=0,len(arr)
            while lo<hi:
                mid=(lo+hi)//2
                if arr[mid]<target:
                    lo=mid+1
                else:
                    hi=mid
            ans+=len(arr)-lo
        return ans
        """
        n=len(nums)
        for i in range(n):
            nums[i]=dig_sum(nums[i])
        gap=max(1,d)
        cnt={}
        ans=0
        for j in range(gap,n):
            left=nums[j-gap]
            if left in cnt:
                cnt[left]+=1
            else:
                cnt[left]=1
            if nums[j] in cnt:
                ans+=cnt[nums[j]]
        return ans