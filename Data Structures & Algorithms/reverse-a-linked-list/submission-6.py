# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr:
            # keep reference of nextnode to transverse
            nextnode = curr.next
            # transverse curr node.
            curr.next = prev
            # setup for next iteration
            prev = curr
            curr = nextnode
            # return the new head of the list
        return prev