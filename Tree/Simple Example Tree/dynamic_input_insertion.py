class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

arr=list(map(int,input("Enter Elements: ").split()))

nodes=[]
#making them all values as nodes
for i in arr:
    nodes.append(node(i))

#connecting that nodes from left
for i in range(len(arr)):
    if 2*i+1<len(arr):
        nodes[i].left=nodes[2*i+1]
    if 2*i+2<len(arr):
        nodes[i].right=nodes[2*i+2]

root=nodes[0]
print("Tree created Successfully..")

#for printing leaves an 9 nodes 
print("Leaf Value",root.left.left.left.data)
print("Leaf Value",root.left.left.right.data)
print("Leaf value",root.left.right.data)
print("Leaf Value",root.right.left.data)
print("Leaf Value",root.right.right.data)
