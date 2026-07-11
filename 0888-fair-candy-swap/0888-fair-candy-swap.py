class Solution:
    def fairCandySwap(self, aliceSizes: List[int], bobSizes: List[int]) -> List[int]:
        s = set(bobSizes)
        delta = (sum(bobSizes) - sum(aliceSizes)) // 2
        for i in aliceSizes:
            if i + delta in s:
                return [i, i + delta]