class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        ans = 0
        for i in range(num1, num2 + 1):
            s = str(i)
            for j in range(1, len(s) - 1):
                is_peak = int(s[j]) > int(s[j-1]) and int(s[j]) > int(s[j+1])
                is_valley = int(s[j]) < int(s[j-1]) and int(s[j]) < int(s[j+1])
                if is_peak or is_valley:
                    ans += 1
        return ans