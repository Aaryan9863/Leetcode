# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head
        dummy=ListNode(float('-inf'),head)
        lmax=head
        temp=head.next
        while temp:
            if temp.val<lmax.val:
                temp2=dummy
                while temp2.next.val<temp.val:
                    temp2=temp2.next
                lmax.next=temp.next
                temp.next=temp2.next
                temp2.next=temp
                temp=lmax.next
            else:
                lmax=temp
                temp=temp.next
        return dummy.next