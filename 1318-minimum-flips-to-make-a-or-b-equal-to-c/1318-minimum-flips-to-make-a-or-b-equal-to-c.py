class Solution:
    def minFlips(self, a: int, b: int, c: int) -> int:
        #Method 1
        ans=0
        while a or b or c :
            x, y = a&1, b&1
            z=c&1
            if (x|y) != z:
                if z:
                    ans+=1
                else:
                    if x==y:
                        ans+=2
                    else:
                        ans+=1
            a>>=1
            b>>=1
            c>>=1
        
        return ans
        #Method 2
        """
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
        """