class Solution:
    def minSetSize(self, arr: List[int]) -> int:
        hm={}
        ans=0
        res=0
        size=len(arr)
        for i in arr:
            if i not in hm:
                hm[i]=1
            else:
                hm[i]+=1
        new=[]
        for i in hm:
            new.append([i,hm[i]])
        new.sort(key=lambda x: -x[1])
        target=(size+1)//2
        for i in new:
            res+=i[1]
            ans+=1
            if res>=target:
                break
        return ans