class Solution:
    def taskSchedulerII(self, tasks: List[int], space: int) -> int:
        hm={i:-1 for i in tasks}
        ans=0
        for i in range(len(tasks)):
            ans+=1 
            if hm[tasks[i]]==-1:
                hm[tasks[i]]=ans 
            else:
                ans=max(ans,hm[tasks[i]]+space+1)
                hm[tasks[i]]=ans
        return ans