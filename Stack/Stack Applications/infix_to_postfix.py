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

stack=[]
postfix=''
for ch in infix:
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
while stack:
    postfix+=stack.pop()
print("Postfix is",postfix)
