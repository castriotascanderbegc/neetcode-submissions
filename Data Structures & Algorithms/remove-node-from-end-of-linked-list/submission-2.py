# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head.next:
            head = None
        else:
            curr, slow, fast = head, head, head
            count = 0
            while curr:
                curr = curr.next
                count += 1

            if count == n:
                return head.next
                
            for i in range((count - n)):
                slow = fast
                fast = fast.next
        
            # now at this point fast points to node to be removed and slow points to prev node
            next_node = fast.next if fast else None
            slow.next = next_node
        return head
