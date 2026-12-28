# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if head is None:
            return

        def reverse(node, li):

            if node is None:
                reverse.head = li.pop()
                return

            li.append(node)

            reverse(node.next, li)
            if li:
                nextNode = li.pop()
                nextNode.next = None
                node.next = nextNode

        li = []
        reverse.head = None
        reverse(head, li)

        return reverse.head
        