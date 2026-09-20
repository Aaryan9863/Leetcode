class Solution:
    def reverseDegree(self, s: str) -> int:
        ans=0
        size=len(s)
        for i in range(size):
            ans+=((ord('z')-ord(s[i])+1)*(i+1))
        return ans