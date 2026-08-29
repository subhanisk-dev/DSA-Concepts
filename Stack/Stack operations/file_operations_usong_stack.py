#implementations of stack by files
#undo and redo operations

undo_stack=[]
redo_stack=[]
filename="text.txt"
with open(filename,'w') as f:
    pass

while True:
    print("1.Write")
    print("2.Undo")
    print("3.Redo")
    print("4.Display")
    print("5.Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        text=input("Enter your text: ")
        undo_stack.append(text)
        redo_stack.clear()
        with open(filename,'a') as f:
            f.write(text+"\n")
        print("Text passed successfuly....")
    elif choice==2:
        if len(undo_stack)==0:
            print("Nothing to Undo...")
        else:
            last=undo_stack.pop()
            redo_stack.append(text)
            with open(filename,'w') as f:
                for line in undo_stack:
                    f.write(line+"\n")
                print("Undo Successfully")
    elif choice==3:
        if len(redo_stack)==0:
            print("Nothing To Redo")
        else:
            last=redo_stack.pop()
            undo_stack.append(last)
            with open(filename,'w') as f:
                for line in undo_stack:
                    f.write(line+"\n")
                print("Redo Succesfully")
    elif choice==4:
        print("Displaying the file..")
        with open(filename,'r') as f:
            data=f.read()
            if data="":
                print("File is empty..")
            else:
                print(data)
    elif choice==5:
        print("Exitting the program...")
        exit()
    else:
        print("Invalid Chooice...")
