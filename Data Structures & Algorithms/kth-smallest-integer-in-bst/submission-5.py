# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallestRecursive(self, root: Optional[TreeNode], k: int) -> int:
        nodes, = [], 0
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

        return nodes[k - 1]

    
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int: 
        stack = []
        n = 0
        curr = root
        while curr or stack:
            while curr:
                stack.append(curr)
                curr = curr.left
            
            curr = stack.pop()
            n += 1
            if n == k:
                return curr.val
            curr = curr.right
        