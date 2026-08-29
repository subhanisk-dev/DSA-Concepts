class node():
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
head=None
tail=None
n=int(input("Enter No.Of Nodes: "))
for _ in range(n):
    data=int(input("Enter Value: "))
    newnode=node(data)
    if head is None:
        head=newnode
        tail=newnode
    else:
        tail.next=newnode
        newnode.prev=tail
        tail=newnode
temp=head
while temp:
    print(temp.data,end="<->")
    temp=temp.next
print("None")
