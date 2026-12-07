# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def rangeSumBST(self, root, low, high):
        """
        :type root: Optional[TreeNode]
        :type low: int
        :type high: int
        :rtype: int
        """
        self.result = 0

        def inorder(node, low, high):
          if not node:
            return None

          if node.val < low:
            inorder(node.right, low, high)

          elif node.val > high:
            inorder(node.left, low, high)

          else:
            self.result += node.val
            inorder(node.left, low, high)
            inorder(node.right, low, high)

        inorder(root, low, high)
        
        return self.result