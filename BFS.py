print("Sistem Penjadwalan Sederhana")

from collections import deque

graph = {
    "Dasar Pemrograman":["Struktur Data", "Basis Data"],
    "Struktur Data":["AI"],
    "AI":["Machine Learning"],
    "Basis Data":[],
    "Machine Learning":["Deep Learning"],
    "Deep Learning":[]
}

def bfs(start,goal):

    queue=deque([[start]])
    visited=set()

    while queue:

        path=queue.popleft()
        node=path[-1]

        if node==goal:
            return path
        
        if node not in visited:
            visited.add(node)

            for neighbor in graph[node]:
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)

    return None
start = "Dasar Pemrograman"
goal = "Deep Learning"

result = bfs(start,goal)

print("Jalur pengambilan mata kuliah :")
print(result)

print("\n")

from collections import deque
print("====================================\n")
print("Algoritma Pencarian untuk Sistem Navigasi\n")

graph = {
    "A":["B","C"],
    "B":["D"],
    "C":["E","F"],
    "D":["G"],
    "E":["G"],
    "F":["G"],
    "G":[]
}

def dfs(node, goal, path, visited):
    
    path.append(node)
    visited.add(node)

    if node == goal:
        return path
    
    for neighbor in graph[node]:
        if neighbor not in visited:
            result = dfs(neighbor, goal, path.copy(),visited)
            if result:
                return result
            
    return None
        
start="A"
goal="G"

path = dfs(start,goal,[],set())

print("Jalur navigasi:")
print(path)