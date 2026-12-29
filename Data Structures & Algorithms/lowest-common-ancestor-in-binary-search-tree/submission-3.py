# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def traverse(root, p, q):
    if p.val < root.val and q.val < root.val:
        return traverse(root.left, p, q)
    if p.val > root.val and q.val > root.val:
        return traverse(root.right, p, q)

    if p.val == root.val or q.val == root.val:
        return root
    
    if p.val < root.val and q.val > root.val:
        return root
    if p.val > root.val and q.val < root.val:
        return root

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        lowest = traverse(root, p,q)

        return lowest
