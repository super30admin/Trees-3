# Did this code successfully run on Leetcode :Yes 

 # Time Complexity : O(n)  #creating 2n new arrays for n nodes
        # Space Complexity : o(n) 
        #Intutuion
        #Instead of creating a new list every time, when both the calls are done, 
        #we'll pop that element from the temporary array and add when necessary. 
        #by doing so we reducel deep copies(creating new arrays) and remove from the same ARR every time.
        # so we reduce T(o)- O(h*n/2) and S(O)-O(h). 
    class Solution:
        def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
            self.res=[]
            self.k=targetSum
            self.helper(root,[],0)
            return self.res


        def helper(self, root, arr,sum):
            #Base
            if root==None:
                return
            #logic
            if root.left==None and root.right==None:        #leaf
                if(sum+root.val==self.k):
                    self.res.append(arr + [root.val])
                return
            
            sum+=root.val
            arr.append(root.val)
            self.helper(root.left, arr,sum)
            self.helper(root.right, arr,sum)
            arr.pop()

#Intution
#T(o)- O(h*n)  -> We are creating n deep copies for all the nodes. 
#S(O)-O(nh)+o(h).    ->same as above
     class Solution:
        def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
            self.res=[]
            self.k=targetSum
            self.helper(root,[],0)
            return self.res


        def helper(self, root, arr,sum):
            #Base
            if root==None:
                return
            #logic
            if root.left==None and root.right==None:        #leaf
                if(sum+root.val==self.k):
                    self.res.append(arr + [root.val])
                return
            
            sum+=root.val
            self.helper(root.left, arr + [root.val],sum)
            self.helper(root.right, arr + [root.val],sum)

       