# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # The new .next is the prev node
        # the new prev is the the next node

        # need to track the current node 

        curr = head
        prev = None

        # Alg
        #Iterate through the current Linked List
        # changing the new next to to the prev node 
        # changing the new prev to the next node
        # change the curr and prev trackers
        # we stop when the current link is None 
        # then we can return curr.prev which should be the start of the new node

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        return prev