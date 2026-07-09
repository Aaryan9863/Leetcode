# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #Method 1
        """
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
        """
        #Method 2 (MATH)
        s1, s2 = [], []
        while l1:
            s1.append(l1.val)
            l1 = l1.next
        while l2:
            s2.append(l2.val)
            l2 = l2.next
        c, head = 0, None
        while s1 or s2 or c:
            if s1:
                v1 = s1.pop()
            else:
                v1 = 0
            if s2:
                v2 = s2.pop()
            else:
                v2 = 0
            tot = v1 + v2 + c
            c = tot // 10
            node = ListNode(tot % 10)
            node.next = head
            head = node
        return head