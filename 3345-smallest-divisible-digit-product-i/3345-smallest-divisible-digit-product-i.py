class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        while True:
            mul=1
            copyn=n
            while copyn>0:
                mul*=copyn%10
                copyn//=10
                if mul==0:
                    return n
                elif mul%t==0:
                    return n
            n+=1