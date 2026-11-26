class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        def backtrack(path):
            if len(path)==len(nums):
                ans.append(path[::])
                return 
            else:
                for num in nums:
                    if num in path:
                        continue
                    else:
                        path.append(num)
                    backtrack(path)
                    path.pop()
        backtrack([])
        return ans