# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:           # if we have an empty list or only one node in the linked list simply return it
            return head
        stack = []                              # create a stack to push nodes into
        while head:                             # moving through the linked list
            stack.append(head)                  # append entire node in the stack
            head = head.next                    # move forward in the linked list
                                                
        head = stack.pop()                      # point the new head to the laste node of the original linked list
        curr = head                             # set a pointer to this new head
        for i in range(len(stack)):             # move through the stack          
            curr.next = stack.pop()             # set the next node to the node popped from the stack
            curr.next.next = None               # next node.next is still pointing to original node in the linked list, need to break chaining
            curr = curr.next                    # move to next node
        return head                             # return the head
        