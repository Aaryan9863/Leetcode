class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        stack=[]
        d={}
        val=[False]*26
        for i in s:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in s:
            d[i]-=1
            idx = ord(i)-ord('a')
            if val[idx]:
                continue
            while stack!=[] and ord(stack[-1])-ord(i)>0 and d[stack[-1]]>0:
                top=stack.pop()
                val[ord(top)-ord('a')]=False
            stack.append(i)
            val[idx]=True  
        return "".join(stack)