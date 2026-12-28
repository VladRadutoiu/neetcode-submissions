# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        if head is None:
            return None

        di = {}

        def getLength(node, index):
            if node is None:
                getLength.n = index
                return

            di[index] = node

            getLength(node.next, index+1)

        getLength.n = 0
        getLength(head, 0)

        def func(node, index, li):
            if node is None:
                li.append(None)
                return

            if getLength.n - index >= index:
                li.append(getLength.n - index)
                li.append(index)
            
            func(node.next, index+1, li)

        li = [0]
        func(head.next, 1, li)

        def order(li, index):
            if index + 1 >= len(li):
                return
            current = di[li[index]]
            if not li[index + 1]:
                current.next = None
                print(f'Node {current.val} goes to node None')
                return

            nextNode = di[li[index + 1]]
            current.next = nextNode
            if nextNode.val == current.val:
                current.next = None
                print(f'Node {current.val} goes to None')
                return

            print(f'Node {current.val} goes to node {nextNode.val}')
            order(li, index + 1)
        
        print(li)
        order(li, 0)

