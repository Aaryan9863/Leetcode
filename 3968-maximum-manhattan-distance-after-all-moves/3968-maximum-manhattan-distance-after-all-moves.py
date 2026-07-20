class Solution:
    def maxDistance(self, moves: str) -> int:
        x,y=0,0
        b=0
        for i in moves:
            if i=="U":
                y+=1
            elif i=="D":
                y-=1
            elif i=="L":
                x-=1
            elif i=="R":
                x+=1
            elif i=="_":
                b+=1
        return abs(x)+abs(y)+b