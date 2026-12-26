# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        l=head
        n=None
        while l:
            d=ListNode(0)
            d.val=l.val
            d.next=n
            n=d
            l=l.next
        return n
