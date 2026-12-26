# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        head1=list1
        head2=list2
        t=ListNode(0)
        headn=t
        while head1 and head2:
            if head1.val<head2.val:
                headn.next=ListNode(head1.val)
                head1=head1.next
            else:
                headn.next=ListNode(head2.val)
                head2=head2.next
            headn=headn.next
        while head1:
            headn.next=ListNode(head1.val)
            head1=head1.next
            headn=headn.next
        while head2:
            headn.next=ListNode(head2.val)
            head2=head2.next
            headn=headn.next
        return t.next
            