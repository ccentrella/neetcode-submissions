# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Use two pointers to find position without needing to reverse list

        dummy = ListNode(next=head)
        left = dummy
        right = head

        for _ in range(n):
            right = right.next

        # Now update both pointers to find the location
        while right:
            right = right.next
            left = left.next

        # Now remove the node
        left.next = left.next.next

        return dummy.next