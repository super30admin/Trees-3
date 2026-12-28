// Time Complexity : O(n * h), where n is the number of nodes and h is the height of the tree (O(n^2) in the worst case)
// Space Complexity : O(h), for the recursion stack and the current path (not counting the result)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// I need every path from the root to a leaf whose values add up to targetSum, so I explore the tree with recursion.
// I keep the current path in a list and its total in sum.
// At each node, I add its value to both, and if the node is null, I simply return.
// Then I explore the left subtree and the right subtree.
// A node with no children is a leaf, so that is where I check if sum equals targetSum.
// When it matches, I add a copy of the list to result, because my original list keeps changing.
// Before going back up, I remove the last value (backtracking), so the same list works for the next path.
// sum is passed by value, so I don't need to subtract anything from it.
/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    List<List<Integer>> result;
    public List<List<Integer>> pathSum(TreeNode root, int targetSum) {
        result=new ArrayList<>();
        recursive(root,new ArrayList<>(),0,targetSum);
        return result;
    }
    public void recursive(TreeNode root,List<Integer> list,int sum,int targetSum){
        if(root==null)return ;
        list.add(root.val);
        sum+=root.val;
        recursive(root.left,list,sum,targetSum);
        recursive(root.right,list,sum,targetSum);
        if(root.left==null && root.right==null){
            if(sum==targetSum){
                result.add(new ArrayList<>(list));
            }
        }
        list.remove(list.size()-1);

    }
}
