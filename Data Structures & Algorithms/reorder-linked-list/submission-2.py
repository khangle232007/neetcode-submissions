# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find the midpoint of the list
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Cut the list into 2 halfs
        second = slow.next
        slow.next = None

        # Reverse the second half
        prev = None
        curr = second
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        # initialize the new heads of both lists
        first = head
        second = prev

        while second:
            tmp_1 = first.next
            tmp_2 = second.next
            first.next = second
            second.next = tmp_1
            first = tmp_1
            second = tmp_2
        


