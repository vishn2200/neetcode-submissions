# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return head
        else:
            pre = None
            cur = head
            while cur.next is not None:
                tmp = cur
                # print("tmp before: ", tmp.val)
                cur = cur.next
                # print("tmp after: ", tmp.val)
                tmp.next = pre
                # print(pre.val)
                # pre.next = None
                pre = tmp
                # print(pre.val, pre.next.val)
            # print(pre.next.next.val)
            cur.next = pre
            return cur
