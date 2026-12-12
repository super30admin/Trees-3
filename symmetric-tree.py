# space Complexity : O(n)  
# Time Complexity : O(n)  
# Did this code successfully run on Leetcode :Yes 

#Intution(Recursive)

class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        return self.dfs(root,root)
    def dfs(self,p,q):
        
        if not p and not q:
            return True
        if not p or not q:
            return False
        
        return  p.val==q.val and  self.dfs(p.left,q.right) and self.dfs(p.right,q.left)

    
        