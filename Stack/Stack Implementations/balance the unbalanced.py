#balance the unbalanced
stack=[]
exp=input("Enter the espression: ")
result=''
for ch in exp:
    if ch in'(':
        stack.append(ch)
        result+=ch
    elif ch in ')':
        if len(stack)==0:
            result='('+result
            result+=')'
        else:
            stack.pop()
            result+=')'
    else:
        result+=ch
while len(stack)>0:
    result+=')'
    stack.pop()
print("Balanced: ",result)
