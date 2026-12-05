# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        
        stk = [root]
        result = []

        while stk:
            node = stk.pop()

            if node.left:
                if node.left.left is None and node.left.right is None:
                    result.append(node.left.val)
                stk.append(node.left)

            if node.right: stk.append(node.right)

        return sum(result)
