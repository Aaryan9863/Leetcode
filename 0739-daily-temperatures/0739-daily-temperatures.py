class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        size = len(temperatures)
        ans = [0] * size
        for i in range(size - 1, -1, -1):
            if not stack:
                ans[i] = 0
            elif stack[-1][0] <= temperatures[i]:
                while stack and stack[-1][0] <= temperatures[i]:
                    stack.pop()
                if not stack:
                    ans[i] = 0
                else:
                    ans[i] = stack[-1][1] - i
            else:
                ans[i] = 1
            stack.append((temperatures[i], i))
        return ans