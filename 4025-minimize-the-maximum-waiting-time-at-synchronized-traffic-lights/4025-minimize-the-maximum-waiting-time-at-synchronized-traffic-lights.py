class Solution:
    def minPenalty(self, period: int, lights: list[int], arrivalTime: list[int]) -> int:
        ans=0
        light=max(lights)
        for i in range(len(arrivalTime)):
            if arrivalTime[i]%period>=light:
                ans=max(ans,period- arrivalTime[i]%period)
        return ans