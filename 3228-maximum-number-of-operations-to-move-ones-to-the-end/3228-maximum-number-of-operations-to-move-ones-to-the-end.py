class Solution:
    def maxOperations(self, s: str) -> int:
        n = len(s)
        ans,count1 = 0,0
        for i in range(n):
            if s[i] == '1':
                count1 += 1
            elif i > 0 and s[i - 1] == '1':
                ans += count1
        return ans