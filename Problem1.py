# Time Complexity : O(n^2)
# Space Complexity : O(h)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Use dfs to explaore all the root to leaf paths
#          2. When a root to leaf path sum is equal to the target sum, append that path to the result.
#          3. After each depth check pop the top element from the path.


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        res = []
        path = []
        def dfs(node, currSum):
            if not node:
                return
            
            path.append(node.val)
            if not node.left and not node.right and currSum + node.val == targetSum:
                res.append(path[:])
            
            dfs(node.left, currSum + node.val)
            dfs(node.right, currSum + node.val)
            path.pop()
        dfs(root, 0)
        return res
                

