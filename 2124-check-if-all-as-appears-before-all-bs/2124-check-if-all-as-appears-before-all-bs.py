class Solution:
    def checkString(self, s: str) -> bool:
        flag=0
        for i in s:
            if i=="b":
                if flag!=1:
                    flag=1
            else:
                if flag==1:
                    return False           
        return True