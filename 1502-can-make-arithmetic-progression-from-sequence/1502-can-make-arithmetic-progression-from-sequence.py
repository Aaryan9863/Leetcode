class Solution:
    def canMakeArithmeticProgression(self, arr: List[int]) -> bool:
        arr.sort()
        for i in range(len(arr)-1):
            if i==0:
                diff=arr[i+1]-arr[i]
            elif arr[i+1]-arr[i]!=diff:
                return False
        return True