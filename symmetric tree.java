// Time Complexity : O(n), where n is the number of nodes in the tree
// Space Complexity : O(n), for the queue and the level list
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No


// Your code here along with comments explaining your approach
// A tree is symmetric when every level reads the same from left to right and from right to left.
// I use a queue to go through the tree level by level.
// For each level, I take exactly size nodes from the queue and store their values in a list.
// If a node is null, I add 101 to keep its position, since no real node can have that value.
// For every real node, I add both children to the queue, even when they are null.
// Then I compare the list from both ends using left and right pointers.
// If any pair doesn't match, I set check to false.
// If every level matches, I return true.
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
    public boolean isSymmetric(TreeNode root) {
        Queue<TreeNode> q=new LinkedList<>();
        if(root==null)return true;
        boolean check=true;
        q.add(root);
        while(!q.isEmpty()){
            int size=q.size();
            List<Integer> list=new ArrayList<>();
            for(int i=0;i<size;i++){
                TreeNode curr=q.poll();
                if(curr==null){
                    list.add(101);
                    continue;
                }
                list.add(curr.val);
                q.add(curr.left);
                q.add(curr.right);
            }
            int left=0;
            int right=list.size()-1;
            while(left<right){
                if(list.get(left)==list.get(right)){
                    left++;
                    right--;
                }
                else{
                    check=false;
                    break;
                }
            }
        }
        return check;
    }
}
