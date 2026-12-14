# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        nodes = []
        n = 0
        def inorder(root, n):
            if not root:
                return
            if n == k:
                return

            inorder(root.left, n)

            nodes.append(root.val)
            n += 1

            inorder(root.right, n)
        
        inorder(root, n)

        print(nodes)

        return nodes[k - 1]
        