class Solution:
    def sortByBits(self, arr: List[int]) -> List[int]:
        def numberof1bits(num):
            ans=0
            nums=num
            while num!=0:
                ans+=1
                num=num&(num-1)
            return (ans,nums)
        arr.sort(key=numberof1bits)
        return arr