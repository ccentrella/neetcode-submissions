class ListNode:

    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = self.previous = None

class LRUCache:

    # Use a hashmap combined with doubly linked list

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.left = ListNode("Left", 0)
        self.right = ListNode("Right", 0)

        self.left.next = self.right
        self.right.previous = self.left

    def get(self, key: int) -> int:
        value = self.remove(key)
        if value != -1:
            self.add(key, value)

        return value

    def put(self, key: int, value: int) -> None:
        self.remove(key)
        self.add(key, value)

    def remove(self, key):
        if key not in self.cache:
            return -1

        node = self.cache[key]
        node.previous.next = node.next
        node.next.previous = node.previous

        del self.cache[key]

        return node.val

    def add(self, key, value):
        node = ListNode(key, value)
        node.previous = self.right.previous
        node.next = self.right

        self.right.previous.next = node
        self.right.previous = node
        
        self.cache[key] = node

        if len(self.cache) > self.capacity:
            node = self.left.next

            self.left.next = node.next
            node.next.previous = self.left

            del self.cache[node.key]
        
