# Binary Search Tree Node
class TreeNode:
    def __init__(self, key = None, val = None ,left = None, right = None):
        self.key = key
        self.val = val
        self.left = left
        self.right = right

# Implementation for a Binary Search Tree Map
class TreeMap:
    
    def __init__(self):
        self.root = None

    def insert(self, key: int, val: int) -> None:

        def insertHelper(root: TreeNode, key: int, val: int) -> TreeNode:
            if not root:
                return TreeNode(key=key, val=val)

            if root.key > key:
                root.left = insertHelper(root.left, key, val)
            elif root.key < key:
                root.right = insertHelper(root.right, key, val)
            else:
                root.val = val
            
            return root
        
        self.root = insertHelper(self.root, key, val)

    def get(self, key: int) -> int:

        def getNode(root: TreeNode, key: int) -> TreeNode:
            curr = root
            while curr:
                if key > curr.key:
                    curr = curr.right
                elif key < curr.key:
                    curr = curr.left
                else:
                    return curr
            return curr
        
        node = getNode(self.root, key)

        return node.val if node else -1

    def getMin(self) -> int:

        def minValueNode(root: TreeNode) -> TreeNode:
            curr = root
            while curr and curr.left:
                curr = curr.left
            return curr
        
        minNode = minValueNode(self.root)

        return minNode.val if minNode else -1


    def getMax(self) -> int:

        def maxValueNode(root: TreeNode) -> TreeNode:
            curr = root
            while curr and curr.right:
                curr = curr.right
            return curr
        
        maxNode = maxValueNode(self.root)

        return maxNode.val if maxNode else -1


    def remove(self, key: int) -> None:
        
        def removeHelper(root: TreeNode, key: int) -> TreeNode:

            def minValueNode(root: TreeNode) -> TreeNode:
                curr = root
                while curr and curr.left:
                    curr = curr.left
                return curr
            
            if not root:
                return None

            if root.key > key:
                root.left = removeHelper(root.left, key)
            elif root.key < key:
                root.right = removeHelper(root.right, key)
            
            else:
                if not root.left:
                    return root.right
                elif not root.right:
                    return root.left
                else:
                    minNode = minValueNode(root.right)

                    root.key = minNode.key
                    root.val = minNode.val

                    root.right = removeHelper(root.right, minNode.key)
            
            return root

        self.root = removeHelper(self.root, key)


    def getInorderKeys(self) -> List[int]:
        res = []

        def inorder(root: TreeNode):
            if not root:
                return
            inorder(root.left)
            res.append(root.key)
            inorder(root.right)

        inorder(self.root)

        return res

