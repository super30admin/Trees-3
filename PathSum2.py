class Solution:
    def pathSum(self, root, targetSum):
        # I start from the root and keep track of the path and its sum.
        # Whenever I reach a leaf, I check if the sum matches the target.
        # If it matches, I add that path to the result and continue checking the remaining branches.

        result = []

        def dfs(node, current_sum, path):
            if not node:
                return

            path.append(node.val)
            current_sum += node.val

            if not node.left and not node.right:
                if current_sum == targetSum:
                    result.append(path[:])
            else:
                dfs(node.left, current_sum, path)
                dfs(node.right, current_sum, path)

            path.pop()

        dfs(root, 0, [])

        return result


# Time Complexity: O(n * h) - We visit each node and may copy a path of height h.
# Space Complexity: O(h) - The recursion stack and current path take up to h space.
# Output space is not counted.