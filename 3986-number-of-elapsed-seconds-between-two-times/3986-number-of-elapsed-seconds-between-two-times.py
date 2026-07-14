class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        return (3600*(-int(startTime[:2])+int(endTime[:2]))+60*(-int(startTime[3:5])+int(endTime[3:5]))+(-int(startTime[6:8])+int(endTime[6:8])))
        