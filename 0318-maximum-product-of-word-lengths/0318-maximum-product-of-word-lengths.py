class Solution:
    def maxProduct(self, words: List[str]) -> int:
        #Brute Force
        newarr=[]
        ans=0
        sizearr=[]
        size=len(words)
        for i in words:
            newarr.append(set(i))
            sizearr.append(len(i))
        for i in range(size):
            for j in range(i,size):
                if newarr[i]-newarr[j]==newarr[i]:
                    ans=max(ans,sizearr[i]*sizearr[j])
        return ans
        #Redo Later with Bit Masking