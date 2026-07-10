class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        r=len(digits)-1
        carry=1
        while r>=0 and carry!=0:
            if digits[r]==9:
                digits[r]=0
                carry=1
            else:
                digits[r]+=1
                carry=0
                break
            r-=1
        if carry==1:
            return [1]+digits
        else:
            return digits
