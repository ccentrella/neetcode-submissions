# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def __init__(self):
        self.result = 0

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.dfs(root)
        return self.result
    
    def dfs(self, root):
        # Use postorder traversal

        if not root:
            return 0

        left = self.dfs(root.left)
        right = self.dfs(root.right)

        # The diameter is the combination of the left and right arms
        self.result = max(self.result, left + right)

        return 1 + max(left, right)