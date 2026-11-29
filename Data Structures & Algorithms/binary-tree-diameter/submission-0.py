# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.result = 0

        #return the height
        def dfs(curr):
            if not curr:
                return 0

            #height of the left and right sub tree
            left = dfs(curr.left)
            right = dfs(curr.right)

            self.result = max(self.result, left+right)

            dia = 1 + max(left, right)
            return dia
            
        dfs(root)
        return self.result

        