class Solution:
    def numWays(self, s: str) -> int:
        #Solution 1
        """
        cnt1=0
        size=len(s)
        for i in s:
            if i=="1":
                cnt1+=1
        if cnt1%3!=0:
            return 0
        if cnt1==0:
            return ((size-1)*(size-2)//2)%(10**9+7)
        val=cnt1//3
        pre,post=0,0
        left,right=1,1
        for i in s:
            if pre==val and i!="1":
                left+=1
            elif i=="1":
                pre+=1
            elif pre>val:
                break
        for i in range(size-1,-1,-1):
            if post==val and s[i]!="1":
                right+=1
            elif s[i]=="1":
                post+=1
            elif post>val:
                break
        return (left*right)%(10**9+7)
        """
        #solution 2 (Shorter)
        MOD=10**9+7
        n=len(s)
        ones=s.count("1")
        if ones%3!=0:
            return 0
        if ones==0:
            return ((n-1)*(n-2)//2)%MOD
        target=ones//3
        cnt=first_cut=second_cut=0
        for ch in s:
            if ch=="1":
                cnt+=1
            if cnt==target:
                first_cut+=1
            elif cnt==2*target:
                second_cut+=1
            elif cnt>2*target:
                break
        return (first_cut*second_cut)%MOD