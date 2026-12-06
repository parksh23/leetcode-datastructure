# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isValidBST(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        def validation(node, min_val=float('-inf'), max_val=float('inf')):
          if not node:
            return True

          if not (min_val < node.val < max_val):
            return False

          return (validation(node.left, min_val, node.val)) and (validation(node.right, node.val, max_val))

        return validation(root)