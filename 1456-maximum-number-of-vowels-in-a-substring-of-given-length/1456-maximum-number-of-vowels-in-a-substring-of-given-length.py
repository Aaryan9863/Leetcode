class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        curr=0
        size=len(s)
        st=set()
        for i in "aeiou":
            st.add(i)
        for i in range(k):
            if s[i] in st:
                curr+=1
        maxval=curr
        for i in range(k,size):
            if s[i] in st:
                curr+=1
            if s[i-k] in st:
                curr-=1
            maxval=max(maxval,curr)
        return maxval