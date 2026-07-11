class Solution:
    def fairCandySwap(self, aliceSizes: List[int], bobSizes: List[int]) -> List[int]:
        s = set(bobSizes)
        difference = (sum(bobSizes) - sum(aliceSizes)) // 2
        for i in aliceSizes:
            if i + difference in s:
                return [i, i + difference]