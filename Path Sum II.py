#Problem 1

# Start at the root with running sum 0 and an empty path list, and keep a shared res list to collect all valid paths.
# At each node if curr is None, return immediately. Otherwise, add curr.val to num and append curr.val to path.
# At a leaf node (not curr.left and not curr.right): If num == targetSum, save a snapshot path into res.
# Explore both subtrees: Recurse on curr.left and curr.right with the updated num and shared path.
# Backtrack on exit: Before returning from curr, pop curr.val from path so path reflects only the active root-to-current-node branch as recursion unwinds.


#T: O(n*h)
#S: O(h), Where n is the number of nodes and h is the height of the given tree.

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        res = []

        def preOrder(curr, num, path):
            if not curr:
                return 0

            num += curr.val
            path.append(curr.val)

            if not curr.left and not curr.right and num == targetSum:
                res.append(path[:])

            preOrder(curr.left, num, path)
            preOrder(curr.right, num, path)

            path.pop()

        preOrder(root, 0, [])
        return res