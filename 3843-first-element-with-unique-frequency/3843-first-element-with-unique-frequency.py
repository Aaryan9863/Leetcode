class Solution:
    def firstUniqueFreq(self, nums: List[int]) -> int:
        count={}
        for i in nums:
            if i in count:
                count[i]+=1
            else:
                count[i]=1
        freq={}
        for i in count.values():
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        for i in nums:
            if freq[count[i]] == 1:
                return i
        return -1