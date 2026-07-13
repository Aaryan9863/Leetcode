class Solution:
    def removeOccurrences(self, s: str, part: str) -> str:
        stack=""
        psize=len(part)
        for i in s:
            stack+=i
            if stack[len(stack)-psize:] == part:
                stack = stack[:len(stack)-psize]
        return stack