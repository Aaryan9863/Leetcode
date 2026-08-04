class Solution:
    def countTasks(self, tasks: List[int], shifts: List[int]) -> List[int]:
        #Giving TLE
        """
        size,tsize=len(shifts),len(tasks)
        ans=[0]*size
        p0,p1,p2,rem_task=0,0,0,tasks[0]
        while p2<size:
            remain=shifts[p1]
            while p0<tsize and remain>=rem_task:
                remain-=rem_task
                p0+=1
                if p0<tsize:
                    rem_task=tasks[p0]
            if p0<tsize:
                rem_task-=remain
                ans[p2]=tsize-p0
            else:
                ans[p2]=0
                p0,rem_task=0,tasks[0]
            p1+=1
            p2+=1
        return ans
        """
        n,m=len(tasks),len(shifts)
        pref=[0]*(n+1)
        for i in range(n):
            pref[i+1]=pref[i]+tasks[i]
        total=pref[n]
        ans=[0]*m
        curr_work=0
        for j in range(m):
            curr_work+=shifts[j]
            if curr_work>=total:
                ans[j]=0
                curr_work=0
            else:
                low=0
                high=n
                k=0
                while low<=high:
                    mid=(low+high) //2
                    if pref[mid]<=curr_work:
                        k=mid
                        low=mid+1
                    else:
                        high=mid-1
                ans[j]=n-k
        return ans