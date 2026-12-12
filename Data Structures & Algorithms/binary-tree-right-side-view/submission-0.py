# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        if not root:
            return []

        # Show last node on each level
        output = []
        queue = deque([root])
        while queue:
            rightmost_node = None

            for _ in range(len(queue)):
                node = queue.popleft()

                rightmost_node = node

                if node.left:
                    queue.append(node.left)
                
                if node.right:
                    queue.append(node.right)

            output.append(rightmost_node.val)

        return output