# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def func(node, li):
            if node is None:
                return

            if all(i <= node.val for i in li):
                func.total += 1

            func(node.left, li + [node.val])
            func(node.right, li + [node.val])
        
        func.total = 0
        func(root, [])

        return func.total
        