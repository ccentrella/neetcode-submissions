# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # Record largest value so far when traversing to each node
        # Then compare this to the node's value

        return self.dfs(root, float("-inf"))

    # Top down, preorder traversal
    # Because each parent is the ancestor of both children
    def dfs(self, root, max_value):
        if root is None:
            return 0

        count = 1 if root.val >= max_value else 0
        max_value = max(max_value, root.val)

        return count + self.dfs(root.left, max_value) + self.dfs(root.right, max_value)