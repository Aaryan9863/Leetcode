class Solution:
    def findTheDistanceValue(self, arr1: List[int], arr2: List[int], d: int) -> int:
        ans=len(arr1)
        arr2.sort()
        for i in range(len(arr1)):
            left = 0
            right = len(arr2) - 1
            while left <= right:
                mid = (left + right) // 2
                if abs(arr1[i] - arr2[mid]) <= d:
                    ans-= 1
                    break
                elif arr1[i] < arr2[mid]:
                    right = mid - 1
                else:
                    left = mid + 1     
        return ans                 