#Vertical order Traversal
from collections import deque,defaultdict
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

def vert_order(root):
    if root is None:
        print("Its Empty")
        return
    mp=defaultdict(list)
    q=deque()
    q.append((root,0))
    while q:
        node,hd=q.popleft()
        mp[hd].append(node.data)
        if node.left:
            q.append((node.left,hd-1))
        if node.right:
            q.append((node.right,hd+1))
    print("Vertical Order Traversal :")
    for hd in sorted(mp):
        print(*mp[hd])
    print(mp)
    print(sorted(mp))

vert_order(root)
