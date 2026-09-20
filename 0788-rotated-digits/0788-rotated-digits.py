class Solution:
    def rotatedDigits(self, n: int) -> int:
        def check_digits_all(number):
            return all(char in "108" for char in str(abs(number)))
        st=set()
        @cache
        def solve(s):
            if s in st:
                return True
            str_s=str(s)
            for i in str_s:
                if i in "374":
                    return False
            if check_digits_all(s):
                return False
            st.add(s)
            return True
        ans=0
        for i in range(1,n+1):
            if solve(i):
                ans+=1
        return ans

