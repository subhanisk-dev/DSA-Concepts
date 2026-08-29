def dfs(node):
    visited.add(node)
    print("Visit:",node)
    for adj in graph[node]:
        if adj not in visited:
            print("From",node,"to",adj)
            dfs(adj)
        print("Back Tracking from",node)

graph={
    'A':['B','C','D'],
    'B':['A','C','G','F'],
    'C':['A','B','D','G'],
    'D':['A','C','E'],
    'E':['D','F'],
    'F':['B','E'],
    'G':['B','C']
}
visited=set()
start=input("Enter The starting point: ")
dfs(start)
