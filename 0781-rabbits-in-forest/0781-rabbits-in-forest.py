class Solution:
    def numRabbits(self, answers: List[int]) -> int:
        ht={}
        ans=0
        for i in answers:
            if i not in ht:
                ht[i]=1
            else:
                ht[i]+=1
        for i in ht:
            while ht[i]>0:
                ans+=i+1
                ht[i]-=i+1
        return ans