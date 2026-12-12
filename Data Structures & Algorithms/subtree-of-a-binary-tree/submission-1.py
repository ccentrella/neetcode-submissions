# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # Starting at some node, we need to make sure the rest of the tree is the same
        # Naive way is to call this on each node of root

        # If we reach here, the root node of the subtree does not even exist
        if not root:
            return False

        # If we reach here, we can now check the trees
        # However, we must keep going if false bc this problem can contain duplicates
        if root.val == subRoot.val and self.isSubtreeSame(root, subRoot):
            return True
        
        # Otherwise we need to keep searching to find it
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def isSubtreeSame(self, p, q):
        if not p and not q:
            return True

        if not p or not q or p.val != q.val:
            return False

        return (self.isSubtreeSame(p.left, q.left) and
                self.isSubtreeSame(p.right, q.right))