# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        f=head
        ans=[float('inf'),-1]
        clist=[]
        if not f or not f.next or not f.next.next:
            return [-1,-1]
        prev,curr,nxt=f,f.next,f.next.next
        i=1
        while nxt:
            if prev.val>curr.val and curr.val<nxt.val:
                clist.append(i)
            elif prev.val<curr.val and curr.val>nxt.val:
                clist.append(i)
            prev=curr
            curr=nxt
            nxt=nxt.next
            i+=1
        size=len(clist)
        if size<=1:
            return [-1,-1]
        for i in range(size-1):
            if ans[0]>clist[i+1]-clist[i]:
                ans[0]=clist[i+1]-clist[i]
        ans[1]=clist[-1]-clist[0]
        return ans