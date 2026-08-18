class Solution:
    def nearestDrone(self, drones: list[list[int]], target: list[int]) -> int:
        ans=-1
        curr=float('inf')
        for i in range(len(drones)):
            if abs(drones[i][0]-target[0])+abs(drones[i][1]-target[1])<curr and abs(drones[i][0]-target[0])+abs(drones[i][1]-target[1])<=drones[i][2]:
                ans=i
                curr=abs(drones[i][0]-target[0])+abs(drones[i][1]-target[1])
        return ans