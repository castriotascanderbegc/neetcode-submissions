# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# Pre-order Traversal --> Prioritize parent node, left, right
def preorder(self, root:TreeNode) -> None:
    if not root:
        return
    print(root.val)
    self.preorder(root.left)
    self.preorder(root.right)



class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return 

        # swap
        temp = root.left
        root.left = root.right
        root.right = temp

        # recursively process left and right child
        self.invertTree(root.left)
        self.invertTree(root.right)

        # return root
        return root
        