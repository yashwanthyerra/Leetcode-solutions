# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDiffInBST(self, root: TreeNode | None) -> int:

        def inorder(root):

            if root is None:
                return []

            return inorder(root.left) + [root.val] + inorder(root.right)


        arr = inorder(root)

        ans = float("inf")


        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                if (arr[j]-arr[i] ) < ans:
                    ans  = arr[j]-arr[i] 

        return ans