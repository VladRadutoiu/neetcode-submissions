# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        if root is None:
            return None

        def func(node):

            if node is None:
                return

            func(node.left)
            func.index += 1
            if func.index == k:
                func.element = node.val
                return
            func(node.right)

        func.index = 0
        func.element = -1

        func(root)

        return func.element