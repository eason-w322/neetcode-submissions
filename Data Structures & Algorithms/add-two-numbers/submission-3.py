# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy

        remaining = 0
        while l1 and l2:
            total = l1.val + l2.val + remaining
            remaining = 0
            if total >= 10:
                total -= 10
                remaining = 1
            curr.next = ListNode(val = total)
            curr = curr.next
            l1 = l1.next
            l2 = l2.next
        
        while l1:
            val = l1.val + remaining
            remaining = 0
            if val >= 10:
                val -= 10
                remaining = 1
            curr.next = ListNode(val)
            curr = curr.next
            l1 = l1.next
        
        while l2:
            val = l2.val + remaining
            remaining = 0
            if val >= 10:
                val -= 10
                remaining = 1
            curr.next = ListNode(val)
            curr = curr.next
            l2 = l2.next
        
        
        if remaining != 0:
            curr.next = ListNode(val = remaining)
        
        return dummy.next
            
            
        