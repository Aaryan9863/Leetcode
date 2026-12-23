class Solution:
    def reverseWords(self, s: str) -> str:
        s=s.split()
        t=""
        for i in range(len(s)):
            if i!=len(s)-1:
                t=t+s[len(s)-i-1]+" "
            else:
                t=t+s[len(s)-i-1]
        return t

        