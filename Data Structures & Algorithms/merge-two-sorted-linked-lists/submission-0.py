# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode()
        tail = dummy
        a = list1
        b = list2
        while a or b:
            if a and b and a.val <= b.val:
                tail.next = a
                a = a.next
            elif a and b:
                tail.next = b
                b = b.next
            elif a:
                tail.next = a
                a = a.next
            else:
                tail.next = b
                b = b.next
            tail = tail.next

        return dummy.next