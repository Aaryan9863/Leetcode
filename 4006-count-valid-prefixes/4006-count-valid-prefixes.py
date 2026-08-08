class Solution:
    def countValidPrefixes(self, s: str) -> int:
        count1=0
        count0=0
        ans=0
        for i in s:
            if i=="1":
                count1+=1
            else:
                count0+=1
            if abs(count1-count0)<=1:
                ans+=1
        return ans