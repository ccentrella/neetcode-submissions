# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# IDK WHY COMMENTS SAY THIS IS EASY
# The negative case, especially when no positive number has been found, is VERY tricky

class Solution:
    def __init__(self):
        self.result = float("-inf")

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # Use post order traversal similar to diameter problem
        self.dfs(root)
        return self.result

    def dfs(self, root):

        if not root:
            return 0

        # These two clamps are REQUIRED to solve this problem
        # Would never think of this without hint from Claude
        # It is impossible to solve this in a maintainable way without clamping exactly here
        left = max(self.dfs(root.left), 0)
        right = max(self.dfs(root.right), 0)

        self.result = max(self.result, root.val + left + right)

        return root.val + max(left, right)