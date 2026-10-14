class Solution:
    def maxSumOfSquares(self, num: int, sum: int) -> str:
        if num*9<sum:
            return ""
        elif sum<10:
            return str(sum)+(num-1)*"0"
        else:
            f="9"*(sum//9) + str(sum%9) + (num-len("9"*(sum//9)) -1)*"0"
        return f[0:num]