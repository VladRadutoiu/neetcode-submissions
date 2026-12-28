# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        if root is None:
            return []

        li = []

        def func(node, li, height):
            if node is None:
                return

            if height + 1 > len(li):
                li.append([node.val])
            else:
                li[height].append(node.val)

            func(node.left, li, height + 1)
            func(node.right, li, height + 1)

        func(root, li, 0)

        return li