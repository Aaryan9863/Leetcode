class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        hm={i:[] for i in range(numCourses)}
        for c,p in prerequisites:
            hm[c].append(p)
        visited=set()
        def DFS(c):
            if c in visited:
                return False
            if hm[c]==[]:
                return True
            visited.add(c)
            for i in hm[c]:
                if not DFS(i):
                    return False
            visited.remove(c)
            hm[c]=[]
            return True
        for i in range(numCourses):
            if not DFS(i):
                return False
        return True
        