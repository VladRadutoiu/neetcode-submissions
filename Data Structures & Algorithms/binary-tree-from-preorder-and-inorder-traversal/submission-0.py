# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        def func(node, start, end):

            if start >= end:
                return

            if func.index >= len(inorder):
                return

            inorderIndex = inorder.index(preorder[func.index])
            func.index += 1

            node.val = inorder[inorderIndex]
            node.left = TreeNode(
                None,
                None,None
            ) if start < inorderIndex else None
            node.right = TreeNode(
                None,
                None,None
            ) if inorderIndex + 1 < end else None

            func(node.left, start, inorderIndex)
            func(node.right, inorderIndex + 1, end)

        
        func.index = 0

        root = TreeNode(
            0,
            None,
            None
        )

        func(root, 0, len(inorder))

        return root