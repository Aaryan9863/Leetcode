class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        temp=x
        ans=0
        while temp:
            k=temp%10
            ans=ans*10+ k
            temp//=10
        return x==ans