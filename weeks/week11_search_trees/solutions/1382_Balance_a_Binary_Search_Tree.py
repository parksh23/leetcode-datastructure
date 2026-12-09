# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def balanceBST(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: Optional[TreeNode]
        """
        balance_array = []

        def inorder(node, result):
          if not node:
            return

          inorder(node.left, result)
          result.append(node.val)
          inorder(node.right, result)

        inorder(root, balance_array)

        def function(left, right):
          if left > right:
            return None

          mid = (left + right) // 2
          node = TreeNode(balance_array[mid])

          node.left = function(left, mid - 1)
          node.right = function(mid + 1, right)

          return node

        return function(0, len(balance_array) - 1)