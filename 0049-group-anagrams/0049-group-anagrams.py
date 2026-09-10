class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        ans={}
        for s in strs:
            count=[0]*26
            for ch in s:
                count[ord(ch)-ord('a')]+=1
            key=tuple(count)
            if key not in ans:
                ans[key]=[]
            ans[key].append(s)
        return list(ans.values())