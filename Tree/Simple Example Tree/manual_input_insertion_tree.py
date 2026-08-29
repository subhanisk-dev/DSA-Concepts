class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

root=node(10)
root.left=node(20)
root.right=node(30)
root.left.left=node(40)
root.left.right=node(50)

print("Tree Succesfully Created..")
print("leaf value",root.left.left.data)
print("leaf value",root.left.right.data)
print("leaf value",root.right.data)
