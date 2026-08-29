#Post Order
class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data,end=" ")

root=node("A")
root.left=node("B")
root.right=node("C")
postorder(root)
