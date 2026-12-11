class Solution:
    def numWays(self, s: str) -> int:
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