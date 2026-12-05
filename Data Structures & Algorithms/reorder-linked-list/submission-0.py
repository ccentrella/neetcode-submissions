# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # SCREW LINKED LISTS
        array = []
        current = head
        while current:
            array.append(current)
            current = current.next

        # Now convert back
        left, right = 0, len(array) - 1
        dummy = ListNode()
        current = dummy
        while left < right:
            current.next = array[left]
            current.next.next = array[right]

            current = current.next.next
            left += 1
            right -= 1

        # Handle last edge case for odd-numbered lists where left = right
        if left == right:
            current.next = array[left]
            current = current.next

        # REQUIRED: Otherwise the node will contain a cycle
        current.next = None
