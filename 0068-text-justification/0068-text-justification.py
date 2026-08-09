class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        newarr=[len(x) for x in words]
        n=len(words)
        res=[]
        r=0
        while r<n:
            q=[]
            l=0
            while r<n and (l+newarr[r]+len(q)<=maxWidth):
                q.append(words[r])
                l+=newarr[r]
                r+=1
            if r==n or len(q)==1:
                s=" ".join(q)
                s+=" "*(maxWidth-len(s))
                res.append(s)
            else:
                space=maxWidth-l
                qsize=len(q)-1
                gap=space//qsize
                extra=space%qsize
                s=""
                for i in range(qsize):
                    pad=gap
                    if i<extra:
                        pad+=1
                    s+=q[i]+" "*pad
                s+=q[-1]
                res.append(s)
        return res