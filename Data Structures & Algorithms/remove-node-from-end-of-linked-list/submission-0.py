# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        if head is None:
            return None

        def func(parent, node, index):
            if node is None:
                func.length = index
                return

            func(node, node.next, index + 1)

            if func.length - n == index:
                if parent:
                    parent.next = node.next
                print(node.val)

        func.length = 0

        func(None, head, 0)

        if func.length == n:
            head = head.next

        return head
