#Deletion at End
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
