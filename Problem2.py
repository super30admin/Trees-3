# Time Complexity : O(n^2)
# Space Complexity : O(h)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Use dfs to check the left subtree against right subtree.
#          2. _mirror function takes left and right node of a root and compares it.
#          3. Base check of if not root avoids the null pointer exeption or AttributeError (in python) when calling the _mirror function.



# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if not root:
            return True
        
        def _mirror(l, r):
            if not l or not r:
                return l is r
            
            if l.val != r.val:
                return False
            
            return _mirror(l.left, r.right) and _mirror(l.right, r.left)
        
        return _mirror(root.left, root.right)


            