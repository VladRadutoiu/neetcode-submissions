# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        def func(prev, lists):
            mini = float('inf')
            listIndex = -1
            for index, node in enumerate(lists):
                if node:
                    if node.val < mini:
                        mini = node.val
                        listIndex = index

            if listIndex != -1:
                lists[listIndex] = lists[listIndex].next
            else:
                return

            newNode = ListNode(
                mini
            )
            prev.next = newNode

            func(newNode, lists)
            
        emptyNode = ListNode()
        func(emptyNode, lists)
        head = emptyNode.next

        return head
