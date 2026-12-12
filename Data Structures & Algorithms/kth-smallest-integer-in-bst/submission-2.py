# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # In order traversal

        tree_path = []

        def dfs(root):
            if root is None:
                return

            dfs(root.left)
            tree_path.append(root.val)
            dfs(root.right)

        dfs(root)

        # Once here, it is already in sorted order
        return tree_path[k-1]