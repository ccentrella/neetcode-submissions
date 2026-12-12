# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        return self.isSubtreeBalanced(root)[0]

    def isSubtreeBalanced(self, root):

        if root is None:
            return True, 0

        left_balanced, left_distance = self.isSubtreeBalanced(root.left)
        right_balanced, right_distance = self.isSubtreeBalanced(root.right)
        distance = abs(left_distance - right_distance)
        is_balanced = left_balanced and right_balanced and distance <= 1

        return is_balanced, 1 + max(left_distance, right_distance)