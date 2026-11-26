class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #pattern: recursion dfs
        #idea: check is all edges connected as a valid tree
        #detect cycle
        visited = set()

        def dfs(node, parent):
            #base case: cycle detected - return False
            if node in visited:
                return False
            #mark node as visited
            visited.add(node)

            #recursion
            #how to access neighbor?
            dfs(node, parent)
            return True

        return dfs(-1)
            
