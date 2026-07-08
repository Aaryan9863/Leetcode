# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: Optional[ListNode]) -> int:
        ans=0
        f=head
        while f:
            ans<<=1
            if f.val==1:
                ans=ans|1
            f=f.next
        return ans
        