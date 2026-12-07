# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # Have lookahead pointer to verify that there are k steps. Then repeat

        # Both of these always increment forward
        lookahead = head
        current = head

        dummy = ListNode()
        previous_start, start = dummy, dummy

        while True:
            counter = 0
            previous_start = start
            start = lookahead
            while lookahead and counter < k:
                lookahead = lookahead.next
                counter += 1
            
            # Outer loop ends once there are no longer k items
            if counter < k:
                previous_start.next = start
                break

            # Now reverse linked list up to and including previous pointer
            previous = None
            for _ in range(k):
                temp = current.next
                current.next = previous

                previous = current
                current = temp

            # Chain the grouped lists
            # On first iteration, it sets the dummy
            previous_start.next = previous

        return dummy.next
