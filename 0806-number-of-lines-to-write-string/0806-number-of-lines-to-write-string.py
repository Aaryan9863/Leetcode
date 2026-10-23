class Solution:
    def numberOfLines(self, widths: List[int], s: str) -> List[int]:
        size=0
        lines=1
        for i in s:
            if size+(widths[ord(i)-ord('a')])>100:
                size=widths[ord(i)-ord('a')]
                lines+=1
            else:
                size+=widths[ord(i)-ord('a')]
        return [lines,size]