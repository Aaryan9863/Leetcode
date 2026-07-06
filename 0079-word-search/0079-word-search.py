class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row,col=len(board),len(board[0])
        path=set()
        len_word=len(word)
        def dfs(r,c,i):
            if i==len_word:
                return True
            if  ((r,c) in path) or (r<0 or c<0 or r>=row or c>=col) or word[i]!=board[r][c]:
                return False
            path.add((r,c))
            res=dfs(r+1,c,i+1) or dfs(r,c+1,i+1) or dfs(r-1,c,i+1) or dfs(r,c-1,i+1)
            path.remove((r,c))
            return res
        for i in range(row):
            for j in range(col):
                if dfs(i,j,0):
                    return True
        return False