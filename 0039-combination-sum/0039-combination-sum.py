class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        ans = []
        size = len(candidates)
        def back(i, target):
            if target == 0:
                res.append(list(ans)) 
                return
            if target < 0 or i >= size: 
                return
            ans.append(candidates[i])
            back(i, target - candidates[i])
            ans.pop()
            back(i + 1, target)
        back(0, target)
        return res