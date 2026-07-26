class Solution:
    def largestInteger(self, n: int, s: int) -> int:
        if s>9*n:
            return -1
        if s==0:
            return 0
        digits=[]
        while s>0:
            digit=min(9,s)
            digits.append(str(digit))
            s-=digit
        while len(digits)<n:
            digits.append('0')
        return int("".join(digits))