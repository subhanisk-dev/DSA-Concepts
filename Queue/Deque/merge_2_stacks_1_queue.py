#merge 2 stacks using queue or deque

from collections import deque
q=deque()
stack1=[]
stack2=[]
n1=int(input("enter The size of Stack1: "))
for _ in range(n1):
    stack1.append(int(input("Enter value: ")))

n2=int(input("enter The size of Stack1: "))
for _ in range(n2):
    stack2.append(int(input("Enter value: ")))

while stack1:
    q.appendleft(stack1.pop())
while stack2:
    q.appendleft(stack2.pop())

print("Queuue is",q)
