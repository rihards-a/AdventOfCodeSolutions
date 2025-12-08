from itertools import combinations

with open('8/input.txt', 'r') as file:
    coords = [tuple(map(int, line.split(','))) for line in file.read().splitlines()]
    n = len(coords)

    def dist2(a, b):
        return (a[0]-b[0])**2 + (a[1]-b[1])**2 + (a[2]-b[2])**2
    
    def find(v): # v for vertex. returns the topmost parent node/vertex for the given one
        if (v == parent[v]): return v
        parent[v] = find(parent[v]) # optimization: moves up the nodes next to the parent one to speed up future find calls
        return parent[v]
    
    def union(v1,v2): # sets v2s parent node as v1s parent node.
        parent[find(v2)] = find(v1)
    
    # build all edges/distances and sort ascending
    edges = []
    for i, j in combinations(range(n), 2):
        edges.append((dist2(coords[i], coords[j]), i, j))
    edges.sort(key=lambda e: e[0])

    # initialize parent set
    parent = {i:i for i in range(len(coords))}

    # connect the closest nodes with eachother while every node doesn't share a single parent
    disconnected = True
    for _, i, j in edges: 
        union(i, j)
        # global parent
        gp = find(i)
        for x in range(len(coords)):
            if find(x) != gp: # at least 1 node is not part of the same tree
                disconnected = True
                break
            disconnected = False
        if not disconnected: 
            print(coords[i][0] * coords[j][0])
            break
