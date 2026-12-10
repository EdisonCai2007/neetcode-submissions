# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0

        def height(curr):
            if not curr:
                return 0
            elif curr.left or curr.right:
                l_height = height(curr.left)
                r_height = height(curr.right)
                curr_height = 1 + max(l_height, r_height)

                nonlocal res 
                res = max(res, l_height + r_height)
                return 1 + max(l_height, r_height)
            else:
                return 1
        
        height(root)
        return res

#    1
#   / \
#  6   2
#     / \
#    3   4
#   / \   \    
#  5   7   9
# /
#8    