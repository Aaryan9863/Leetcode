class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def backtrack(s,openb,closeb):
            if len(s) == 2 * n:
                res.append(s)
            if openb < n:
                backtrack(s + "(",openb+1,closeb)
            if closeb < openb:
                backtrack(s + ")",openb,closeb+1)
        backtrack("",0,0)
        return res    