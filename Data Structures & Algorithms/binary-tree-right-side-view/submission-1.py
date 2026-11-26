# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # pattern: BFS, queue
        res = []
        q = deque()
        q.append(root)
        #My solution
        # core idea: push every node from L -> R , R will always at last
        while q:
            qLen = len(q)
            level = []
            for i in range(qLen):
                node = q.popleft()  # pop removes last item (right side)
                level.append(node.val)
                # q handle tracking future nodes
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            lastNode = level[-1]
            res.append(lastNode)

        return res
