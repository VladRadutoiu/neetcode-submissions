# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        if not root:
            return True

        def func(node, inorder):
            if not node:
                return

            func(node.left, inorder)

            inorder.append(node.val)

            func(node.right, inorder)

        inorder = []
        func(root, inorder)

        for index in range(0, len(inorder) - 1):
            if inorder[index] >= inorder[index + 1]:
                return False

        return True