# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        # fast and slow pointer method to find the middle of the list

        slow = head
        fast = head.next

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        second = slow.next
        slow.next = None

        # reverse the linked list from slow onwards
        
        prev = None
        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp
        
        # prev is now the linked list and we need to interleave it with the first half of the linked list
        
        while head and prev:
            next_head = head.next
            next_prev = prev.next
            head.next = prev
            prev.next = next_head
            head = next_head
            prev = next_prev
        
        



