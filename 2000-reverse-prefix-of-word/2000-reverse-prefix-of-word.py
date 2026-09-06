class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        idx,size=-1,len(word)
        for i in range(size):
            if word[i]==ch:
                idx=i
                break
        if idx==-1:
            return word
        else:
            ans=word[idx::-1]+word[idx+1:]
            return ans