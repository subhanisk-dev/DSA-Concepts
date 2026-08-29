#Right View

from collections import deque
class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

root=node('A')
root.left=node('B')
root.right=node('C')
root.left.left=node('D')
root.left.right=node('E')
root.right.left=node('F')
root.right.right=node('G')
root.left.left.left=node('H')
root.left.left.right=node('I')

def topview(root):
    if root is None:
        return
    q=deque([root])
    print("RightView")
    while q:
        size=len(q)
        for i in range(size):
            node=q.popleft()
            if i==0:
                print(node.data)
            if i==size-1 and i!=0:
                print(node.data)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
topview(root)
