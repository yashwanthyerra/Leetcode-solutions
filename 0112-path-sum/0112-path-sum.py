# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:


        def dfs(root,the_sum):
            if root is None:
                return False
            the_sum += root.val 
            if root.left is None and root.right is None:
                if the_sum == targetSum:
                    return True 
                return False


            return dfs(root.right,the_sum) or dfs(root.left,the_sum)

        return dfs(root,0)

            

            






         
        

                

            

            
        