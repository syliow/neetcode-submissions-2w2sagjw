# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        #key idea of bst = left < root < right
        #dfs

        def dfs(node):
            #base case
            if not node:
                return None
            #base case: found target node
            if node.val == key:
                node.val = None
            
            dfs(node.left)
            dfs(node.right)
        
        return dfs(root)