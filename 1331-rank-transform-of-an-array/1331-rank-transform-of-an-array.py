class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        new = sorted(list(set(arr)))
        size = len(new)
        res = []
        for i in range(len(arr)):
            left = 0
            right = size - 1
            while left <= right:
                mid = left + (right - left) // 2
                if new[mid] == arr[i]:
                    res.append(mid + 1)
                    break
                elif new[mid] > arr[i]:
                    right = mid - 1
                else:
                    left = mid + 1 
        return res 