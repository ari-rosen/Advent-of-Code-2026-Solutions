import math

content = ""

with open('in.txt', 'r') as file:
    content = file.read()

adj = {line[:line.find('-')]:line[line.find('-')+1:].split(',') for line in content.splitlines()}


to_add = {}
for light, connections in adj.items():
    for connection in connections:
        if connection not in adj:
            if connection in to_add:
                to_add[connection].append(light)
            else:
                to_add[connection] = [light]
        elif light not in adj[connection]:
            adj[connection].append(light)

adj = to_add | adj

def find_corner(adj):
    for light, connections in adj.items():
        if len(connections) == 2:
            return light

def chop_perimeter(adj):
    ptr = find_corner(adj)
    edges = {ptr}
    width = math.sqrt(len(adj)) 
    while ptr is not None and len(edges) < 4 * width - 4:
        for connection in adj[ptr]:
            if connection not in edges and len(adj[connection]) < 4:
                ptr = connection
                edges.add(connection)
                break

    for edge in edges:
        adj.pop(edge, None)
        for connections in adj.values():
            if edge in connections:
                connections.remove(edge)

    return adj

while len(adj) > 1:
    adj = chop_perimeter(adj)

for key in adj.keys():
    print(key)
