# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        
        if head is None:
            return

        di = {}

        def func(node, index):

            di[index] = node

            if index != 0 and index % k == 0:
                parent = di[index - 2*k] if index-2*k in di else None
                # print(f'Parent {index - 2*k}')
                i = index - 1
                while i > index -k and i-1 >= index-k :
                    # print(f'Node {di[i].val} goes to {di[i - 1].val}')
                    prevNode = di[i]
                    nextNode = di[i-1]
                    prevNode.next = nextNode
                    i -=1
                di[i].next = node
                # print(f'Node {di[i].val} goes to {node.val if node else None}')
                if parent:
                    parent.next = di[index-1]  
                    # print(f'Node {parent.val} goes to {di[index-1].val}')

            if node is None:
                return

            func(node.next, index + 1)

        func(head, 0)

        return di[k-1]