#Single Linked List insertion from end & delete from end

class node:
    def __init__(self,data):
        self.data=data
        self.next=None

n=int(input("Enter SLL Size"))
head=None
temp=None
for i in range(n):
    val=int(input("Enter Value:"))
    newnode=node(val)
    if head is None:
        head=newnode
        temp=newnode
    else:
        temp.next=newnode
        temp=newnode

print("Insertion From end..")
current=head
while current is not None:
    print(current.data,end="->")
    current=current.next
print(None)

if head is None:
    print("SLL is empty..")
elif head.next is None:
    head=None #deleting that single element
else:
    temp=head
    while temp.next.next is not None:
        temp=temp.next
    temp.next=None

print("After Deletion from end..")
current=head
while current is not None:
    print(current.data,end="->")
    current=current.next
print(None)
