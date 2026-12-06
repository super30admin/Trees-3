class Solution:
    def isSymmetric(self, root):
        # I compare the left and right sides of the tree at the same time.
        # The left child of one side must match the right child of the other side.
        # If all corresponding values match, the tree is symmetric.

        def check(left, right):
            if not left and not right:
                return True

            if not left or not right:
                return False

            if left.val != right.val:
                return False

            return (check(left.left, right.right) and
                    check(left.right, right.left))

        if not root:
            return True

        return check(root.left, root.right)


# Time Complexity: O(n) - Each node is checked once.
# Space Complexity: O(h) - The recursive call stack depends on the tree height.