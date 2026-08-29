#inifix to prefix
def precedence(op):
    if op in ['+','-']:
        return 1
    if op in ['*','/']:
        return 2
    if op =='^':
        return 3
    return 0

infix=input("Enter Expression: ")
infix=infix[::-1]
#print("after reversing",infix)
temp=''

for ch in infix:
    if ch=='(':
        temp+=')'
    elif ch==')':
        temp+='('
    else:
        temp+=ch
#print("Temp is",temp)
stack=[]
postfix=''
for ch in temp:
    if ch.isalnum():
        postfix+=ch
    elif ch=='(':
        stack.append(ch)
    elif ch==')':
        while stack and stack[-1]!='(':
            postfix+=stack.pop()
        stack.pop()
    else:
        while stack and precedence(stack[-1])>=precedence(ch):
            postfix+=stack.pop()
        stack.append(ch)
#print("Stack is",stack)
#print("Postfix is",postfix)
while stack:
    postfix+=stack.pop()
#print("Postfix is",postfix)

prefix=postfix[::-1]
print("Prefix is",prefix)
