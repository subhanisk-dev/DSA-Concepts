#Single Linked List from begin & Deletion from end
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
print("Insertion from begin")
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
