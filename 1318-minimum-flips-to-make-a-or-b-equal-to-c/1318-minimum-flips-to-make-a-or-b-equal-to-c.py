class Solution:
    def minFlips(self, a: int, b: int, c: int) -> int:
        #Method 1
        """ 
        ans=0
        while a!=0 or b!=0 or c!=0:
            if c&1==1:
                if a&1==0 and b&1==0:
                    ans+=1
            else:
                if a&1==1:
                    ans+=1
                if b&1==1:
                    ans+=1
            a>>=1
            b>>=1
            c>>=1
        return ans
        """
        #Method 2
        ans=0
        t=(a|b)^c
        m=a&b
        f=m&t
        while t!=0:
            if t&1==1:
                ans+=1
            t>>=1
        while f!=0:
            if f&1==1:
                ans+=1
            f>>=1
        return ans