class Solution:
    def numSplits(self, s: str) -> int:
        #My First solution
        """
        hml={}
        hmr={}
        size=len(s)
        l,r,idx=0,size-1,0
        for i in range(r+1):
            if i>idx:
                if s[i] not in hmr:
                    hmr[s[i]]=1
                else:
                    hmr[s[i]]+=1 
            else:
                if s[i] not in hml:
                    hml[s[i]]=1
                else:
                    hml[s[i]]+=1 
        sizel=len(hml)
        sizer=len(hmr)
        if sizel==sizer:
            ans=1
        else:
            ans=0
        for i in range(1,r):
            idx+=1
            if s[idx] in hml:
                hml[s[idx]]+=1
            else:
                hml[s[idx]]=1
                sizel+=1
            hmr[s[i]]-=1
            if hmr[s[i]]==0:
                del hmr[s[i]]
                sizer-=1
            if sizer==sizel:
                ans+=1
        return ans
        """
        #After Removing Redundant lines
        hml={s[0]:1}
        hmr={}
        for ch in s[1:]:
            hmr[ch]=hmr.get(ch,0)+1
        sizel=len(hml)
        sizer=len(hmr)
        if sizel==sizer:
            ans=1
        else:
            ans=0
        for ch in s[1:-1]:
            if ch not in hml:
                sizel+=1
                hml[ch]=1
            hmr[ch]-=1
            if hmr[ch]==0:
                sizer-=1
            if sizel==sizer:
                ans+=1
        return ans