class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        if int(str(n)[::-1])%10==x:
            return False
        while n!=0:
            if n%10==x:
                return True
            n//=10
        return False