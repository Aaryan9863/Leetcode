class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        hm={}
        odd=0
        size=len(s)
        for i in s:
            if i in hm:
                hm[i]+=1
            else:
                hm[i]=1
        for i in hm:
            if hm[i]%2==1:
                odd+=1
        if size<k or odd>k:
            return False
        return True