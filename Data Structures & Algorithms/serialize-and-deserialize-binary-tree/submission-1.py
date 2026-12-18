# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        # Serialize using preorder; use NULL for cutoff nodes
        preorder_array = self.preorder_dfs(root, [])

        return ",".join(preorder_array)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        # First, convert to array, then build recursively
        preorder_array = [int(node) if node != "None" else None for node in data.split(",")]

        return self.build_dfs(iter(preorder_array))

    def preorder_dfs(self, root, result):
        if root is None:
            result.append("None")
            return result

        result.append(str(root.val))
        self.preorder_dfs(root.left, result)
        self.preorder_dfs(root.right, result)

        return result

    def build_dfs(self, preorder):
        # If null, end immediately
        value = next(preorder)
        if value is None:
            return

        node = TreeNode(value)
        node.left = self.build_dfs(preorder)
        node.right = self.build_dfs(preorder)

        return node





