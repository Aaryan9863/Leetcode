class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2==1:
            return False
        stack=[]
        for i in range(len(s)):
            k=len(stack)
            if s[i] in "({[":
                stack.append(s[i])
            elif s[i] in ")}]":
                if k==0:
                    return False
                else:
                    if s[i]==")" and stack[-1]=="(":
                        stack.pop()
                    elif s[i]=="}" and stack[-1]=="{":
                        stack.pop()
                    elif s[i]=="]" and stack[-1]=="[":
                        stack.pop()
                    else:
                        return False
        return len(stack)==0


        