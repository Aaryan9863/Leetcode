class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        while n:
            last=n&1
            if last==(n>>1)&1:
                return False
            n=n>>1
        return True