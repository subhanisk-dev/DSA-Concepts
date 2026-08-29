#Shortest distance for unweighted graph

from collections import deque
graph={
    'A':['B','C','D'],
    'B':['A','C','G','F'],
    'C':['A','B','D','G'],
    'D':['A','C','E'],
    'E':['D','F'],
    'F':['B','E'],
    'G':['B','C']
}

start=input("Enter Starting Point: ")
goal=input("Enter ending Point: ")
queue=deque([[start]])
visited=set()
while queue:
    path=queue.popleft()
    node=path[-1]
    if node==goal:
        print("Shortest Path: ","->".join(path))
        print("Distance:",len(path[-1]))
        break
    if node not in visited:
        visited.add(node)
        for adj in graph[node]:
            new_path=path+[adj]
            queue.append(new_path)
else:
    print("No Path Found !!!")
