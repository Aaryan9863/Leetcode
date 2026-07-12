class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #Method 1
        """
        def close(a):
            return a[0]**2 + a[1]**2
        points.sort(key=close)
        return points[:k]
        """
        #Method 2
        return sorted(points,key=lambda x:x[0]**2+ x[1]**2)[:k]