#Check Balanced or not

stack=[]
exp=input("Enter Expression: ")
balanced=True
if exp=='':
    print("Not Balanced")
else:
    for ch in exp:
        if ch in '([{':
            stack.append(ch)
        elif ch in ')]}':
            if len(stack)==0:
                balance=False
                break
            top=stack.pop()
            if (ch==')' and top!='(') or (ch==']' and top!='[') or (ch=='}' and top!='{'):
                balanced=False
                break
    if len(stack)!=0:
        balanced=False
    if balanced:
        print(exp,"is balanced..")
    else:
        print(exp,"is not balanced...")
