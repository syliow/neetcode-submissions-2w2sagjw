class Solution:
    def checkIfPrerequisite(
        self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]
    ) -> List[bool]:
        adj = defaultdict(list)
        res = []
        for a, b in prerequisites:
            adj[a].append(b)

        # loop through queries, ans them and push to res
        def dfs(crs, u, j):
            # base case
            if crs not in adj:
                return False

            # queries [u, j] check if u is pre-req of j
            for nei in adj[crs]:
                for u, j in enumerate(queries):
                    if not dfs(nei, u, j):
                        return False
            # fallback
            return True
        
        #go through all course
        for i in range(numCourses):
            ans = dfs(i)
            res.append(ans)
        return res
