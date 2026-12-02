# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def searchBST(self, root, val):
        """
        :type root: Optional[TreeNode]
        :type val: int
        :rtype: Optional[TreeNode]
        """
        def order(node, value):
          if not node:
            return 
          
          if node.val == value:
            return node

          if node.val > value:
            return order(node.left, value)
          
          else :
            return order(node.right, value)

        return order(root, val)