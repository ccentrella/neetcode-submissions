# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # We must compare each node against its left and right constraints
        # For the first node, we are bounded by infinity on both sides
        return self.isSubtreeValidBST(root, float("-inf"), float("inf"))

    def isSubtreeValidBST(self, root, low, high):
        
        if not root:
            return True

        # The value must be bounded
        if root.val <= low or root.val >= high:
            return False

        return (
            self.isSubtreeValidBST(root.left, low, root.val) and
            self.isSubtreeValidBST(root.right, root.val, high)
        )
