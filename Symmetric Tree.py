#Problem 2

# If both nodes are null, they are mirrors (return true).
# If only one is null, or their values differ, they are not mirrors (return false).
# Recursively check: The left child of the left node against the right child of the right node.
#                    The right child of the left node against the left child of the right node.
# Return true only if both recursive checks pass.

#T: O(n)
#S: O(h) where h is the tree height.

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def dfs(left, right):
            if not left and not right:
                return True

            if not left or not right:
                return False

            return (left.val == right.val
            and dfs(left.left, right.right)
            and dfs(left.right, right.left))

        return dfs(root.left, root.right)