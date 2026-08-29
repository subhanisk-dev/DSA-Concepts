#Circular Double Linked List insert from begin
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
n=int(input("Enter No.Of nodes"))
head=None
tail=None
for _ in range(n):
    data=int(input("Enter value: "))
    newnode=node(data)
    if head is None:
        head=newnode
        tail=newnode
        head.next=head
        head.prev=head
    else:
        newnode.next=head
        newnode.prev=tail
        head.prev=newnode
        tail.next=newnode
        head=newnode

temp=head
while True:
    print(temp.data,end="->")
    temp=temp.next
    if temp==head:
        break
print(head.data)
