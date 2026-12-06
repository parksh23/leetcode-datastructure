# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def minDiffInBST(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        self.min_distance = float('inf')
        self.prev_value = None

        def inorder(node):
          if not node:
            return None

          inorder(node.left)

          if self.prev_value is not None:
            self.min_distance = min(self.min_distance, node.val - self.prev_value)
          self.prev_value = node.val

          inorder(node.right)

        inorder(root)
        return self.min_distance