class Solution:
    def constructDistancedSequence(self, n: int) -> List[int]:
        ans = [None]*(2*n -1)
        def solve(idx):
            while idx<len(ans) and ans[idx] is not None:
                idx+=1
            if idx==len(ans):
                return True
            for i in range(n,0,-1):
                if i in ans:
                    continue
                if i==1:
                    ans[idx]=1
                    if solve(idx+1):
                        return True
                    ans[idx]=None
                elif idx+i<len(ans) and ans[idx+i] is None:
                    ans[idx]=i
                    ans[idx+i]=i
                    if solve(idx+1):
                        return True
                    ans[idx]=None
                    ans[idx+i]=None
            return False
        solve(0)
        return ans