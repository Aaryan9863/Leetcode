class Solution:
    def maxChunksToSorted(self, arr: List[int]) -> int:
        ans = 0
        max_seen = 0
        for i, val in enumerate(arr):
            max_seen = max(max_seen, val)
            if max_seen == i:
                ans += 1
        return ans