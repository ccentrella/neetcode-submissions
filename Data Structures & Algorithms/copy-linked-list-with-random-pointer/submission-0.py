"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # Create hashmap to map node references to new node

        # First, iterate over original linked list and store in hashmap
        # Store None so we don't need edge case for this
        nodes = {None: None}
        current = head
        while current:
            nodes[current] = Node(current.val)
            current = current.next

        # Now that we have a map, we just have to make the connections
        current = head
        while current:
            new_node = nodes[current]
            new_node.next = nodes[current.next]
            new_node.random = nodes[current.random]
            current = current.next

        return nodes[head]