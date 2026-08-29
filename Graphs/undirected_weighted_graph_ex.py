#Undirected and Weighted Graph
def add_vertex(vertex):
    if vertex not in graph:
        graph[vertex]=[]
def add_edge(v1,v2,weight):
    graph[v1].append((v2,weight))
    graph[v2].append((v1,weight))
def display():
    for vertex in graph:
        print(vertex,"-->",graph[vertex])

graph={}
n=int(input("Enter the Number of vertices: "))
for i in range(n):
    vertex=input("Enter The Vertex: ")
    add_vertex(vertex)
edg=int(input("Enter The number of ages: "))
for i in range(edg):
    v1=input("Enter The First Vertex: ")
    v2=input("Enter The Connecting Vertex: ")
    weight=int(input("Enter The Weight: "))
    add_edge(v1,v2,weight)
print("Graph:")
display()
