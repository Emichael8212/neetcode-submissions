# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # we create what gives us reference to our new head
        # we transverser through list1 and add the node lesser between list1 and list2
        # we check if there is any nodes left from both list1 and list2 and add them
        # return our new head

        dummy = ListNode(0)
        node_pointer = dummy
        while list1 and list2:
            if list1.val < list2.val:
                node_pointer.next = list1
                list1 = list1.next
                
            else:
                node_pointer.next = list2
                list2 = list2.next
            node_pointer = node_pointer.next
        if list1:
            node_pointer.next = list1
        if list2:
            node_pointer.next = list2
        return dummy.next