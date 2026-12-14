class TreeNode:
    def __init__(self, val = None ,left = None, right = None):
        self.left = left
        self.right = right
        self.val = val

class TreeMap:
    
    def __init__(self):
        self.root = None

    def insert(self, key: int, val: int) -> None:

        def insertHelper(root: TreeNode, val: int) -> TreeNode:
            if not root:
                return TreeNode(val=val)

            if root.val[0] > val[0]:
                root.left = insertHelper(root.left, val)
            elif root.val[0] < val[0]:
                root.right = insertHelper(root.right, val)
            else:
                root.val = val
            
            return root
        
        self.root = insertHelper(self.root, (key,val))

    def get(self, key: int) -> int:

        def getNode(root: TreeNode, key: int) -> TreeNode:
            curr = root
            while curr:
                if key > curr.val[0]:
                    curr = curr.right
                elif key < curr.val[0]:
                    curr = curr.left
                else:
                    return curr
            return curr
        
        node = getNode(self.root, key)

        return node.val[1] if node else -1

    def getMin(self) -> int:

        def minValueNode(root: TreeNode) -> TreeNode:
            curr = root
            while curr and curr.left:
                curr = curr.left
            return curr
        
        minNode = minValueNode(self.root)

        return minNode.val[1] if minNode else -1


    def getMax(self) -> int:

        def maxValueNode(root: TreeNode) -> TreeNode:
            curr = root
            while curr and curr.right:
                curr = curr.right
            return curr
        
        maxNode = maxValueNode(self.root)

        return maxNode.val[1] if maxNode else -1


    def remove(self, key: int) -> None:
        
        def removeHelper(root: TreeNode, key: int) -> TreeNode:

            def minValueNode(root: TreeNode) -> TreeNode:
                curr = root
                while curr and curr.left:
                    curr = curr.left
                return curr
            
            if not root:
                return None

            if root.val[0] > key:
                root.left = removeHelper(root.left, key)
            elif root.val[0] < key:
                root.right = removeHelper(root.right, key)
            
            else:
                if not root.left:
                    return root.right
                elif not root.right:
                    return root.left
                else:
                    minNode = minValueNode(root.right)
                    root.val = minNode.val
                    root.right = removeHelper(root.right, minNode.val[0])
            
            return root

        self.root = removeHelper(self.root, key)


    def getInorderKeys(self) -> List[int]:
        res = []

        def inorder(root: TreeNode):
            if not root:
                return
            inorder(root.left)
            res.append(root.val[0])
            inorder(root.right)

        inorder(self.root)

        return res

