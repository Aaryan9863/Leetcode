class Solution:
    def integerBreak(self, n: int) -> int:
        if n<=1:
            return n
        if n==2:
            return 1
        if n==3:
            return 2
        n3=n//3
        if n%3==1:
            n3-=1
            return 3**n3 * 4
        elif n%3==0:
            return 3**n3
        else:
            return 3**n3 *2