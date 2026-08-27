class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        hms={}
        size=len(secret)
        bulls=0
        total=0
        for i in secret:
            if i not in hms:
                hms[i]=1
            else:
                hms[i]+=1
        for i in guess:
            if i in hms:
                total+=1
                hms[i]-=1
                if hms[i]==0:
                    del hms[i]
        for i in range(size):
            if secret[i]==guess[i]:
                bulls+=1
        return str(bulls)+"A"+str(total-bulls)+"B"