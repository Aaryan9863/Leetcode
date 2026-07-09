# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        s1,s2=0,0
        while l1:
            s1=s1*10 +l1.val
            l1=l1.next
        while l2:
            s2=s2*10 +l2.val
            l2=l2.next
        s3=str(s1+s2)
        dummy=ListNode(None)
        l3=ListNode(int(s3[0]))
        dummy.next=l3
        for i in range(1,len(s3)):
            newNode=ListNode(int(s3[i]))
            l3.next=newNode
            l3=newNode
        return dummy.next
