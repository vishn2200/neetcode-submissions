# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None:
            return list2
        elif list2 is None:
            return list1
        else:
            res = ListNode(0, None)
            cur1 = list1
            cur2 = list2
            res_flag = 0
            while cur1 is not None and cur2 is not None:
                if res.val == 0 and res.next is None and res_flag == 0:
                    if cur1.val <= cur2.val:
                        res.val = cur1.val
                        cur1 = cur1.next
                        res.next = None
                        res_cur = res
                    else:
                        res.val = cur2.val
                        cur2 = cur2.next
                        res.next = None
                        res_cur = res
                    res_flag = 1
                else:
                    if cur1.val <= cur2.val:
                        res_cur.next = cur1
                        cur1 = cur1.next
                        res_cur = res_cur.next
                        res_cur.next = None
                    else:
                        res_cur.next = cur2
                        cur2 = cur2.next
                        res_cur = res_cur.next
                        res_cur.next = None 
            else:
                if cur1 is None:
                    res_cur.next = cur2
                    return res
                else:
                    res_cur.next = cur1
                    return res
                    
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 
                
                    