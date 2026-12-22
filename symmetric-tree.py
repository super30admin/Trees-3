"""
Given the root of a binary tree, check whether it is a mirror of itself (i.e., symmetric around its center).

Time Complexity: O(n)
Space Complexity: O(h)
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        self.flag = True
        if root is None: return False
        left = root.left
        right = root.right
        def helper(leftnode, rightnode):
            if leftnode is None and rightnode is not None:
                self.flag = False
                return
            if leftnode is not None and rightnode is None:
                self.flag = False
                return
            if leftnode is None and rightnode is None:
                return
            if leftnode.val != rightnode.val:
                self.flag = False
                return
            helper(leftnode.right, rightnode.left)
            helper(leftnode.left, rightnode.right)
        helper(left, right)
        return self.flag