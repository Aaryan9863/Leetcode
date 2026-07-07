class Solution:
    def sumAndMultiply(self, n: int) -> int:
        stringn=str(n)
        newstr=""
        digitsum=0
        if n==0:
            return 0
        for i in stringn:
            if i=="0":
                pass
            else:
                digitsum=digitsum+int(i)
                newstr=newstr+i
        return digitsum*int(newstr)
        
        