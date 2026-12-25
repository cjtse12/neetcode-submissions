# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # We know lists are sorted so we
        #BC: Compare first and last of head values of the lists
        #lower value is the value then u;date the list to remove that value:
        # continue to do this till no more items in the list are left

        dummy = node = ListNode()
        # start of new linked list
        # keeps a pointer node still on the head as we traverse through the graph

        while list1 and list2:

            #Case: Both list1 and list2 have values
            
            if list1.val > list2.val:
                node.next = list2
                list2 = list2.next

            else:
                node.next = list1
                list1 = list1.next
            
            node = node.next
        
        if not list1:
            node.next = list2
        
        else:
            node.next = list1
        
        return dummy.next
