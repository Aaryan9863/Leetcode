class Solution:
    def checkIfCanBreak(self, s1: str, s2: str) -> bool:
        s1=sorted(s1)
        s2=sorted(s2)
        ans=-1
        for i in range(len(s1)):
            if s1[i]>s2[i]:
                if ans==2:
                    return False
                ans=1
            elif s1[i]<s2[i]:
                if ans==1:
                    return False
                ans=2
        return True