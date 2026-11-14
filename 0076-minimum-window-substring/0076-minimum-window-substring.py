class Solution:
    def minWindow(self,s:str,t:str)->str:
        need={}
        for char in t:
            need[char]=need.get(char,0)+1
        missing=len(t)
        i=l=r=0
        for j in range(1,len(s)+1):
            c=s[j-1]
            if c not in need:
                need[c]=0
            missing-=need[c]>0
            need[c]-=1
            if not missing:
                while i<j and need[s[i]]<0:
                    need[s[i]]+=1
                    i+=1
                if not r or j-i<=r-l:
                    l,r=i,j
        return s[l:r]