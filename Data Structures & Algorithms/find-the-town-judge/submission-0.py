class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        # [[1,3],[4,3],[2,3]]
        # 1 trust 3
        # 4 trust 3
        # 2 trust 3
        # 3 trust nobody, everyone trust 3
        # [[1,3],[2,3],[3,1],[3,2]]
        # 1 trust 3
        # 2 trust 3
        # 3 trust 1
        # 3 trust 2
        # everyone trust diff so -1
        #pattern graph, adj list
        adj = defaultdict(list)
        for a, b in trust:
            adj[a].append(b)
        #if one ppl trust diff as b = -1
        # the b cannot be in a
        trusted = set()
        def dfs(person):
            #base case
            for p in adj[person]:
                if p not in trusted:
                    return -1
                dfs(p)
                #if person is same
                if p not in adj[person]:
                    return p
        return dfs(1)
            