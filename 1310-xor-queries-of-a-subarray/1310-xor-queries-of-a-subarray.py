class Solution:
    def xorQueries(self, arr: List[int], queries: List[List[int]]) -> List[int]:
        size=len(arr)
        pre=[arr[0]]*size
        for i in range(1,size):
            pre[i]=pre[i-1]^arr[i]
        ans=[]
        for left,right in queries:
            if left==0:
                ans.append(pre[right])
            else:
                ans.append(pre[right]^pre[left-1])
        return ans