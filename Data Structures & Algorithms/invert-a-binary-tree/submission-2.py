# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # recursive
        # for each root node
        # append the children
        # reverse them for that node
        def invertNode(node): 
            left, right = None, None
            if not node:
                return
            left = node.left
            right = node.right
           
            node.right = left
            invertNode(left)
                
            node.left = right
            invertNode(right)
        invertNode(root)
        return root


            
            

        