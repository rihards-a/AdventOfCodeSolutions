from itertools import combinations
from math import prod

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

    # connect the closest nodes with eachother, but do create 'loops' (to avoid connecting already joined vertices use Kruskals algorithm)
    edge_count = 10 if len(coords) < 100 else 1000
    for _, i, j in edges[:edge_count]: union(i, j)

    sizes = { i:0 for i in range(len(coords)) }
    for x in range(len(coords)):
        sizes[find(x)] += 1

    print(prod(sorted((sizes.values()), reverse=True)[:3]))

