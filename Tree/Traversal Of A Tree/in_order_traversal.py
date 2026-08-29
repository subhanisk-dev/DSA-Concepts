#InOrder Order
class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

def inorder(root):
    if root:
        inorder(root.left)
        print(root.data,end=" ")
        inorder(root.right)
root=node("A")
root.left=node("B")
root.right=node("C")
inorder(root)
