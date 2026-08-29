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
        head.prev=newnode
        newnode.next=head
        head=newnode
print("Before Deletion :")
temp=head
while temp:
    print(temp.data,end="<->")
    temp=temp.next
print("None")


if head is None:
    print("DLL empty")
elif head.next is None:
    head=None
else:
    temp=head
    while temp.next.next is not None:
        temp=temp.next
    temp.next=None
print("After deletion from end ")
temp=head
while temp:
    print(temp.data,end="<->")
    temp=temp.next
print("None")
