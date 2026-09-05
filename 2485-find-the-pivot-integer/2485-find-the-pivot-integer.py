class Solution:
    def pivotInteger(self, n: int) -> int:
        if n==1:
            return 1
        i=1
        while True:
            if ((i-1)*i)//2==(n*(n+1))//2 -(i*(i+1))//2:
                return i
            elif ((i-1)*i)//2 > (n*(n+1))//2 -(i*(i+1))//2:
                return -1
            i+=1