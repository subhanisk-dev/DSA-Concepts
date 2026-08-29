#Dijkstra's Shortest distance for an node to node

import heapq
graph={
    'A':[('B',4),('C',2),('D',3)],
    'B':[('A',4),('C',1),('G',6),('F',2)],
    'C':[('A',2),('B',1),('D',5),('G',3)],
    'D':[('A',3),('C',5),('E',7)],
    'E':[('D',7),('F',3)],
    'F':[('B',2),('E',3)],
    'G':[('B',6),('C',3)]
}

start=input("Enter Starting Point: ")
goal=input("Enter ending Point: ")

pq=[[0,start]]
distance={node:float("inf") for node in graph}
distance[start]=0
while pq:
    dist,node=heapq.heappop(pq)
    for adj,weight in graph[node]:
        new_dist=dist+weight
        if new_dist<distance[adj]:
            distance[adj]=new_dist
            heapq.heappush(pq,(new_dist,adj))

print("Shortest Path Distance",distance[goal])
