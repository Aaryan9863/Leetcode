class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        d = {"2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"}
        size = len(digits)
        ans = []
        def backtrack(n, s):
            if len(s)==size:
                ans.append(s)
                return
            letters = d[digits[n]]
            for i in letters:
                backtrack(n+1,s+i)
        backtrack(0, "")
        return ans