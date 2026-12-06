# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # Two things:
        # 1. We start at rightside to represent most significant digit instead of left
        # 2. We have to handle carrying, so carry left to right

        addend_1 = l1
        addend_2 = l2
        dummy = ListNode()
        result = dummy
        carry = 0

        # Add both lists
        while addend_1 and addend_2:
            sum = addend_1.val + addend_2.val + carry
            carry = sum // 10
            result.next = ListNode(sum % 10)

            result = result.next
            addend_1 = addend_1.next
            addend_2 = addend_2.next

        # Append remaining digits
        remaining = addend_2 if addend_2 else addend_1
        while remaining:
            sum = remaining.val + carry
            carry = sum // 10
            result.next = ListNode(sum % 10)

            result = result.next
            remaining = remaining.next

        # Append remaining carry
        if carry > 0:
            result.next = ListNode(carry)
            result = result.next

        return dummy.next