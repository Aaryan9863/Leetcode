class Solution:
    def validSquare(self, p1: List[int], p2: List[int], p3: List[int], p4: List[int]) -> bool:
        def solve(p1,p2):
            return (p1[0]-p2[0])**2 + (p1[1]-p2[1])**2
        points=[p1,p2,p3,p4]
        s=set()
        for i in range(4):
            for j in range(i+1,4):
                s.add(solve(points[i],points[j]))
                if solve(points[i],points[j])==0:
                    return False
        return len(s)==2