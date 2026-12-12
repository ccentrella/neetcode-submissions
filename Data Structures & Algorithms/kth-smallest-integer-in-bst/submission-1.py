# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # Screw trees
        # Add to array via BFS, then return item from there
        
        tree_path = []
        queue = deque([root])
        while queue:
            node = queue.popleft()
            tree_path.append(node.val)

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

        # Now sort array
        tree_path = self.bucketSort(tree_path)

        return tree_path[k-1]

    def bucketSort(self, array):
        output = []
        buckets = [0] * 10001
        for integer in array:
            buckets[integer] += 1

        for index, bucket in enumerate(buckets):
            for _ in range(bucket):
                output.append(index)

        return output