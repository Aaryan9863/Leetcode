class Solution:
    def findAllRecipes(self, recipes: list[str], ingredients: list[list[str]], supplies: list[str]) -> list[str]:
        available=set(supplies)
        d={}
        n=len(recipes)
        indeg=[0]*n
        q=[]
        for i in range(n):
            missing=0
            for ing in ingredients[i]:
                if ing not in available:
                    missing+=1
                    if ing in d:
                        d[ing].append(i)
                    else:
                        d[ing]=[i]
            indeg[i]=missing
            if missing==0:
                q.append(i)
        ans=[]
        while q:
            nxt=[]
            for i in q:
                name=recipes[i]
                ans.append(name)
                if name in d:
                    for j in d[name]:
                        indeg[j]-=1
                        if indeg[j]==0:
                            nxt.append(j)
            q=nxt
        return ans