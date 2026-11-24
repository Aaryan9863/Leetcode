class Solution:
    def maxLength(self, arr: List[int]) -> int:
        size=len(arr)
        ans=1
        for i in range(size):
            prod=arr[i]
            gcd=arr[i]
            lcm=arr[i]
            for j in range(i+1,size):
                prod*=arr[j]
                gcd=math.gcd(gcd,arr[j])
                lcm=math.lcm(lcm,arr[j])
                if lcm*gcd==prod:
                    ans=max(ans,j-i+1)
        return ans