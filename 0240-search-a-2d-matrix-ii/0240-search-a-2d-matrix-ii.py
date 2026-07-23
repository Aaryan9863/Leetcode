class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #Divide and Conquer (Important)
        r,c=0,len(matrix[0])-1
        rsize=len(matrix)
        while r<rsize and c>=0:
            if target==matrix[r][c]:
                return True
            elif target>matrix[r][c]:
                r+=1
            else:
                c-=1
        return False