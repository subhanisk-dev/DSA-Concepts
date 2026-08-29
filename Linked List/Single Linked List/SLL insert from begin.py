#Single Linked List from begin
class node:
    def __init__(self,data):
        self.data=data
        self.next=None

n=int(input("Enter SLL Size: "))
head=None
for i in range(n):
    val=int(input("Enter value :"))
    newnode=node(val)
    newnode.next=head
    head=newnode
current=head
while current is not None:
    print(current.data,end="->")
    current=current.next
print(None)
