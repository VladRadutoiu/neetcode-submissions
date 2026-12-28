# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        if l1 is None or l2 is None:
            return None

        head = None

        def func(node1, node2, lead, prev):

            if node1 is None and node2 is None and lead == 0:
                return 

            num1 = node1.val if node1 else 0
            num2 = node2.val if node2 else 0

            s = (num1 + num2 + lead) // 10 
            lead = (num1 + num2 + lead) % 10

            newNode = ListNode(
                lead
            )
            prev.next = newNode

            func(node1.next if node1 else None, node2.next if node2 else None, s, newNode)
            
        emptyNode = ListNode()

        func(l1, l2, 0, emptyNode)

        head = emptyNode.next


        return head