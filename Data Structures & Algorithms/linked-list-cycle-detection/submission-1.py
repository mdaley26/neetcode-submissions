# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # how do we know that a node is not a part of the cycle

        # if theres no index = -1 but we cant know the length so that wont work because we dont know when to stop

        fast, slow = head, head
        while fast and slow:
            fast = fast.next
            if fast:
                fast = fast.next
            slow = slow.next
            if slow and fast and slow == fast: return True
        
        return False
        