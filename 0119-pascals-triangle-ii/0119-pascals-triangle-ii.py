class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        last=[1]
        for i in range(rowIndex+1):
            row = [1]*(i + 1)
            for j in range(1,i):
                row[j] = last[j-1]+last[j]
            last=row
        return last