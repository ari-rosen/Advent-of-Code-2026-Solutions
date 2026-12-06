from collections import deque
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

def fill_edge(local_coord_map, dx, dy):
    ptr = find_corner(adj)
    local_coord_map[ptr] = (0,0)

    if ptr:
        ptr = adj[ptr][dx]
        local_coord_map[ptr] = (dx, dy)
    x = dx
    y = dy
    while ptr is not None:
        for connection in adj[ptr]:
            if connection not in local_coord_map and len(adj[connection]) < 4:
                x += dx
                y += dy
                ptr = connection
                local_coord_map[connection] = (x, y)

        if len(adj[ptr]) == 2:
            break

def fill_rest(local_coord_map):
    def get_id_at(coord):
        return next((light for light, coords in local_coord_map.items() if coords == coord), None)

    def find_light(x, y):
        x_connection = get_id_at((x-1, y))
        y_connection = get_id_at((x, y-1))
        
        if x_connection and y_connection:
            intersections = set(adj[x_connection]) & set(adj[y_connection])
            for intersection in intersections:
                if intersection not in local_coord_map:
                    return intersection

    queue = deque()
    queue.append((1, 1))
    visited = {(1, 1)}
    for _, coord in local_coord_map.items():
        visited.add(coord)

    while queue:
        x, y = queue.popleft()
        light = find_light(x, y)
        if light and light not in local_coord_map:
            local_coord_map[light] = (x, y)

            for next_coord in [(x+1, y), (x, y+1)]:
                if next_coord not in visited:
                    visited.add(next_coord)
                    queue.append(next_coord)

def translate_by_requirement(local_coord_map, requirements):
    requirement_id, (target_x, target_y) = next(iter(requirements.items()))
    (local_x, local_y) = local_coord_map[requirement_id]
    dx = target_x - local_x
    dy = target_y - local_y
    return {id:(x+dx, y+dy) for id, (x, y) in local_coord_map.items()}


def rotate_90(local_coord_map):
    n = math.sqrt(len(local_coord_map))
    return {id:(n-y-1, x) for id, (x, y) in local_coord_map.items()}

def flip_horizontal(local_coord_map):
    n = math.sqrt(len(local_coord_map))
    return {id:(n-x-1, y) for id, (x, y) in local_coord_map.items()}

def flip_vertical(local_coord_map):
    n = math.sqrt(len(local_coord_map))
    return {id:(x,n-y-1) for id, (x, y) in local_coord_map.items()}

def flip_main_diagonal(local_coord_map):
    return {id:(y, x) for id, (x, y) in local_coord_map.items()}

def flip_other_diagonal(local_coord_map):
    n = math.sqrt(len(local_coord_map))
    return {id:(n - y-1, n - x-1) for id, (x, y) in local_coord_map.items()}


def check_valid(local_coord_map, requirements):
    for light, coord in requirements.items():
        if local_coord_map[light] != coord:
            return False
    return True

def test_flip(local_coord_map, requirements, function):
    test = function(local_coord_map)
    test = translate_by_requirement(test, requirements)
    if check_valid(test, requirements):
        print(test['2026'])

local_coord_map = {}
fill_edge(local_coord_map, 1, 0)
fill_edge(local_coord_map, 0, 1)
fill_rest(local_coord_map)

requirements = {'1': (47, 30), '2':(29,59), '3':(56, 35)}
for _ in range(4):
    local_coord_map = rotate_90(local_coord_map)
    translated_coord_map = translate_by_requirement(local_coord_map, requirements)
    if check_valid(translated_coord_map, requirements):
        print(translated_coord_map['2026'])

test_flip(local_coord_map, requirements, flip_horizontal)
test_flip(local_coord_map, requirements, flip_vertical)
test_flip(local_coord_map, requirements, flip_main_diagonal)
test_flip(local_coord_map, requirements, flip_other_diagonal)
