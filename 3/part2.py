content = ""

with open('in.txt', 'r') as file:
    content = file.read()

def check_rotated_square(grid, x, y, dx, dy):
    if y + dy + dx >= len(grid) or x + dx >= len(grid[0]) or x - dy < 0:
        return False

    return grid[y][x] == '#' and \
           grid[y + dy][x + dx] == '#' and \
           grid[y + dy + dx][x + dx - dy] == '#' and \
           grid[y + dx][x - dy] == '#'


def check_pos(grid, x, y):
    count = 0

    for dx in range(len(grid[0]) - x):
        for dy in range(1, min(x + 1, len(grid) - y)):
            if check_rotated_square(grid, x, y, dx, dy):
                count += 1
    
    return count


grid = [list(line) for line in content.splitlines()]

total = 0

for y in range(len(grid)):
    for x in range(len(grid[0])):
        total += check_pos(grid, x, y)

print(total)
