class Solution:
    def punishmentNumber(self, n: int) -> int:
        def punish(s,target):
            if not s and target==0:
                return True
            for j in range(1,len(s)+1):
                val=int(s[:j])
                if val>target:
                    break
                if punish(s[j:],target-val):
                    return True
            return False
        ans=0
        for i in range(1,n+1):
            if punish(str(i*i),i):
                ans+=i*i
        return ans