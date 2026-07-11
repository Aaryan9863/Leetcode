class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #Method 1
        """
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
        """
        #Method 2 (Better Solution)
        ans = [0] * len(temperatures)
        stack = []
        for i in range(len(temperatures) - 1, -1, -1):
            while stack and temperatures[i] >= temperatures[stack[-1]]:
                stack.pop()
            if stack:
                ans[i] = stack[-1] - i
            stack.append(i)
        return ans