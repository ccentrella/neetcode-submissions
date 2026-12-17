class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_position = {value: i for i, value in enumerate(inorder)}

        def build(lo, hi, preorder_index):
            if lo >= hi:
                return None

            val = preorder[preorder_index]
            root = TreeNode(val)
            mid = inorder_position[val]
            root.left = build(lo, mid, preorder_index + 1)
            root.right = build(mid + 1, hi, preorder_index + 1 + mid - lo)
            return root

        return build(0, len(inorder), 0)