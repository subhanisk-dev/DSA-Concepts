#Pre Order
class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

def preorder(root):
    if root:
        print(root.data,end=" ")
        preorder(root.left)
        preorder(root.right)

root=node("A")
root.left=node("B")
root.right=node("C")
preorder(root)
