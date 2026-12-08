from collections import deque

def canFinish(numCourses: int, prerequisites: list[list[int]]) -> bool:
    # 1. Build adjacency list and in-degree array
    adj = {i: [] for i in range(numCourses)}
    indegree = [0] * numCourses
    
    for dest, src in prerequisites:
        adj[src].append(dest)
        indegree[dest] += 1
        
    # 2. Queue for courses with 0 prerequisites
    queue = deque([i for i in range(numCourses) if indegree[i] == 0])
    count = 0
    
    # 3. BFS
    while queue:
        course = queue.popleft()
        count += 1
        
        # Decrease the in-degree of neighboring courses
        for neighbor in adj[course]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
                
    # 4. If count equals numCourses, all courses can be taken
    return count == numCourses

#  directed graph cycle (DFS 3 -state coloring) OR TOPOLOGICAL SORT using kahns algo(BFS based) like indegree(kitne edges andr aa rhe h elem me 
time - O(v+e) v courses e prerequisties h ..and we're visiting both once , space - O(v+e) - graph (adjacency list ) in-degree aur queue maintain krne ko 




        
