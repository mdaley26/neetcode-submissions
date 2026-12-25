# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def dfs(node):
            if not node:
                return False
            elif node.val == subRoot.val:
                return same(node, subRoot) or dfs(node.right) or dfs(node.left)
            return dfs(node.right) or dfs(node.left)

        def same(t1, t2):
            if not t1 and not t2:
                return True
            if not t1 or not t2 or (t1.val != t2.val):
                return False
            return same(t1.right, t2.right) and same(t1.left, t2.left)


        return dfs(root)
        