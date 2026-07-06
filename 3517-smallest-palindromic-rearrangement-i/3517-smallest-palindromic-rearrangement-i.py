class Solution:
    def smallestPalindrome(self, s: str) -> str:
        hm={i:0 for i in "abcdefghijklmnopqrstuvwxyz"}
        odd=-1
        ans=0
        string=""
        for i in s:
            hm[i]+=1
        for i in "abcdefghijklmnopqrstuvwxyz":
            if hm[i]&1==1 and odd==-1:
                odd = [hm[i],i]
                string+=i*(hm[i]//2)
            else:
                string=string+i*(hm[i]//2)
        if odd != -1:
            return string + odd[1] + string[::-1]
        else:
            return string + string[::-1]