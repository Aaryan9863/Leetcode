class Solution:
    def minimumPushes(self, word: str) -> int:
        hm={}
        for i in word:
            if i not in hm:
                hm[i]=1
            else:
                hm[i]+=1
        arr=[[char,count] for char,count in hm.items()]
        size=len(arr)
        ans=0
        arr.sort(key=lambda x:-x[1])
        for i in range(size):
            ans+=(i//8 +1)*arr[i][1]
        return ans