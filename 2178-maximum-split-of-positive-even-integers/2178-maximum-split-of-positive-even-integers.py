class Solution:
    def maximumEvenSplit(self, finalSum: int) -> List[int]:
        if finalSum%2==1:
            return []
        x=1
        s=set()
        while True:
            if finalSum<2*x:
                s.remove(2*x-finalSum)
                s.add(2*x)
                return list(s)
            elif finalSum==2*x:
                s.add(2*x)
                return list(s)
            else:
                finalSum-=2*x
                s.add(2*x)
            x+=1