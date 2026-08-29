#Circular Single Linked List insert from begin
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
n=int(input("Enter No.Of nodes"))
head=None
tail=None
for _ in range(n):
    data=int(input("Enter value: "))
    newnode=node(data)
    if head is None:
        head=newnode
        tail=newnode
        tail.next=newnode
    else:
        newnode.next=head
        tail.next=newnode
        head=newnode
tail.next=head #circular link
temp=head
while True:
    print(temp.data,end="->")
    temp=temp.next
    if temp==head:
        break
print(head.data)
