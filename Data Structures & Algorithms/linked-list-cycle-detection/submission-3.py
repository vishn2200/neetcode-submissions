# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None or head.next is None:
            return False
        else:
            fast = head
            slow = head
            flag = 0
            while fast is not None:
                if fast.next is not None:
                    fast = fast.next.next
                else:
                    return False
                slow = slow.next
                if fast == slow:
                    return True
            else:
                return False
                
