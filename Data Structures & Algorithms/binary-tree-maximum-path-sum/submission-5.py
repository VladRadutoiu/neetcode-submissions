# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        if root is None:
            return

        def func(node):
            if node is None:
                return 0


            leftSum = func(node.left)
            rightSum = func(node.right)

            leftSum = max(leftSum, 0)
            rightSum = max(rightSum, 0)

            result = max(rightSum + leftSum + node.val, 0)

            func.max = max(rightSum + leftSum + node.val, func.max)

            pathSum = max(leftSum, rightSum)

            return max(pathSum + node.val, 0)

        func.max = root.val
        result = func(root)

        return func.max