class Solution:
    def hIndex(self, citations: List[int]) -> int:
        #Using Inbuild Sort Function
        """
        citations.sort()
        size=len(citations)
        for i in range(size):
            if size-i<=citations[i]:
                return size-i
        return 0
        """
        #Without Using Inbuild Sort function (Counting Sort)
        n = len(citations)
        count = [0] * (n + 1)
        for c in citations:
            if c >= n:
                count[n] += 1
            else:
                count[c] += 1
        total = 0
        for i in range(n, -1, -1):
            total += count[i]
            if total >= i:
                return i
        return 0