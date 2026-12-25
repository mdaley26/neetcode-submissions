# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        res = True
        def same(t1, t2):
            nonlocal res
            if not t1 and not t2:
                return
            if not t1 or not t2 or (t1.val != t2.val):
                res = False
                return
            same(t1.right, t2.right)
            same(t1.left, t2.left)
        same(p, q)
        return res
        