class Solution:
    def compress(self, chars: List[str]) -> int:
        l,r =0,0
        size=len(chars)
        idx=0
        while r<size:
            while r<size and chars[l]==chars[r]:
                r+=1
            chars[idx]=chars[l]
            idx+=1
            count=r-l
            if count>1:
                for digit in str(count):
                    chars[idx]=digit
                    idx+=1
            l=r
        return idx