class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        #Using Binary Search
        """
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
        """
        #Using Hashmap
        temp=sorted(set(arr))
        rank=1
        h={}
        for i in temp:
            h[i]=rank
            rank+=1
        ans=[]
        for  num in arr:
            ans.append(h[num])
        return ans