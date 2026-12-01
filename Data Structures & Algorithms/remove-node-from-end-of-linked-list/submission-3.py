# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # like fixed sliding window bcs we know that n is a fixed size
        # dừng node right ở trước node cần xóa để lát chỉnh next
        # có thể sẽ cần xóa head đầu tiên, nên chọn 1 node trước head
        # xóa thì chỉ cần chỉnh next của left là xong

        dummy = ListNode()
        dummy.next = head
        left = right = dummy
        for i in range(n + 1):
            right = right.next
        while right:
            right = right.next
            left = left.next
        left.next = left.next.next
        return dummy.next
        
        