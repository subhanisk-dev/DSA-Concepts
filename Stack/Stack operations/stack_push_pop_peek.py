#Stack Opertaions -- push()
stack=[]
n=int(input("Enter Stack Size: "))
for i in range(n):
    val=int(input("Enter Value: "))
    stack.append(val)
print("Stack after inserting data :",stack)

#stack opertaions
if len(stack)==0:
    print("Stack is empty..")
else:
    removed=stack.pop()
    print("pooped element:",removed)
print("Stack after deleting data: ",stack)

#printing peek element
print("Data ready to be deleted: ",stack[-1])
