class Solution:
    def hIndex(self, citations: List[int]) -> int:
        l,r=0,len(citations)-1
        size=len(citations)
        while l<=r:
            mid=l+ (r-l)//2
            if citations[mid]>=size-mid:
                r=mid-1
            else:
                l=mid+1
        return size-l