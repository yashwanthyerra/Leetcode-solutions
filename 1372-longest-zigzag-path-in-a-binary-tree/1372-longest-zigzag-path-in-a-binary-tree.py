# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestZigZag(self, root: Optional[TreeNode]) -> int:

        q = [[root.left,0,"L"],[root.right,0,"R"]]
        result = 0
        while q:

            node,depth,direction = q.pop(0)

            if node == None:
                continue

            result = max(result,depth+1)

            if node.left == None and node.right == None:
                result = max(result,depth+1)
                continue


            if node.left:
                if direction == "L":
                    q.append([node.left,0,"L"])

                else:
                    q.append([node.left,depth+1,"L"])


            if node.right:
                if direction == "R":
                    q.append([node.right,0,"R"])

                else:
                    q.append([node.right,depth+1,"R"])


        return result



            

            


        





        

 
         


        