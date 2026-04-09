# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head
        counter = 0 
        while fast != None:
            if counter %2 == 0:
                slow = slow.next
                fast = fast.next
            else:
                fast = fast.next
            
            if fast == None or slow == None:
                return False
            
            if slow.val == fast.val and counter != 0:
                return True
            counter += 1
        return False