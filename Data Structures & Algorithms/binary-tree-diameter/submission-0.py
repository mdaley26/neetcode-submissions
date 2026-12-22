# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # diameter of any node is
        # max depth of right child + max depth of left child

        # recursive check right + Left + 1
        res = 0
        def nodeDiameter(node):
            nonlocal res
            if not node:
                return 0
            left = nodeDiameter(node.left)
            right = nodeDiameter(node.right)
            res = max(left+right, res)
            
            return 1 + max(left, right)
        nodeDiameter(root)
        return res
        