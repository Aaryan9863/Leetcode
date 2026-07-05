class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        hm={i:[] for i in range(numCourses)}
        for c,p in prerequisites:
            hm[c].append(p)
        visited,cycle=set(),set()
        ans=[]
        def DFS(c):
            if c in cycle:
                return False
            if c in visited:
                return True
            cycle.add(c)
            for i in hm[c]:
                if not DFS(i):
                    return False
            cycle.remove(c)
            visited.add(c)
            ans.append(c)
            hm[c]=[]
            return True
        for i in range(numCourses):
            if not DFS(i):
                return []
        return ans