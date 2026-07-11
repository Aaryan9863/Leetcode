class Solution:
    def frequencySort(self, s: str) -> str:
        #Method 1 (Using Sort)
        """
        ht={}
        ans=""
        for i in s:
            if i not in ht:
                ht[i]=1
            else:
                ht[i]+=1
        ht = dict(sorted(ht.items(), key=lambda item: item[1], reverse=True))
        for i in ht:
            ans+=i*ht[i]
        return ans
        """
        #Method 2 (Without Sorting)
        ht = {}
        for char in s:
            ht[char] = ht.get(char, 0) + 1
        buckets = [[] for _ in range(len(s) + 1)]
        for char, freq in ht.items():
            buckets[freq].append(char)
        ans = []
        for freq in range(len(buckets) - 1, 0, -1):
            for char in buckets[freq]:
                ans.append(char * freq)
        return "".join(ans)