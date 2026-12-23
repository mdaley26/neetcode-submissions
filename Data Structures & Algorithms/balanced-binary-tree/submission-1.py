# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(node):
            if not node:
                return True, 0
            rBool, rHeight = dfs(node.right)
            lBool, lHeight = dfs(node.left)
            if not rBool or not lBool or abs(rHeight-lHeight) > 1:
                return False, 1+max(lHeight, rHeight)
            else:
                return True, 1+max(lHeight, rHeight)
            
        fBool, height = dfs(root)
        return fBool

        