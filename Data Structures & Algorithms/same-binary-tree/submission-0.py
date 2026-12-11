# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Return true if pretraversal and inorder traversal both return true
        return self.preTraversal(p, q) and self.inOrderTraversal(p, q)

    def preTraversal(self, p: Optional[TreeNode], q: Optional[TreeNode]):

        if p is None and q is None:
            return True

        if p is None or q is None:
            return False

        isEqual = p.val == q.val

        return isEqual and self.preTraversal(p.left, q.left) and self.preTraversal(p.right, q.right)

        
    def inOrderTraversal(self, p: Optional[TreeNode], q: Optional[TreeNode]):
        
        if p is None and q is None:
            return True

        if p is None or q is None:
            return False

        isEqual = p.val == q.val

        return self.inOrderTraversal(p.left, q.left) and isEqual and self.inOrderTraversal(p.right, q.right)