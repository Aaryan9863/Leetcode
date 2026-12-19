class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        size=len(s)
        wordslen=len(words)
        s2=""
        i=0
        while i<wordslen and size>0:
            size-=len(words[i])
            s2+=words[i]
            i+=1
        if size<0:
            return False
        elif s2==s:
            return True
        else:
            return False