class Solution:
    def countVowelPermutation(self, n: int) -> int:
        MOD=10**9+7
        a=1
        e=1
        i=1
        o=1
        u=1
        for j in range(1,n):
            na=(e+i+u)%MOD
            ne=(a+i)%MOD
            ni=(e+o)%MOD
            no=i%MOD
            nu=(i+o)%MOD
            a=na
            e=ne
            i=ni
            o=no
            u=nu
        return (a+e+i+o+u)%MOD