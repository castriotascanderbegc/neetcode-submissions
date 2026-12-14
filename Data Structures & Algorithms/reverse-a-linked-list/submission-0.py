# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:           # if we an empty list or only one node in the linked list simply return it
            return head
        stack = []
        while head:
            stack.append(head)                  # entire node
            head = head.next
                                                # move forward
        head = stack.pop()
        curr = head
        for i in range(len(stack)):
            curr.next = stack.pop()
            curr.next.next = None
            curr = curr.next
        return head    
        