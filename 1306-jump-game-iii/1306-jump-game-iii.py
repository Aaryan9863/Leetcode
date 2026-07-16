class Solution:
    def canReach(self, arr: List[int], start: int) -> bool:
        size=len(arr)
        visited=set() 
        def solve(arr,visited,i):
            if i>=size or i<0:
                return False
            if i in visited: 
                return False
            if arr[i]==0:
                return True
            visited.add(i)
            if solve(arr,visited,i+arr[i]) or solve(arr,visited,i-arr[i]):
                return True
            return False
        return solve(arr,visited,start)