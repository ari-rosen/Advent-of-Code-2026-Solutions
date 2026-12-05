content = ""

with open('in.txt', 'r') as file:
    content = file.read()

def check_pos(grid, x, y, square_size):
    square_size -= 1
    return grid[y][x] == '#' and grid[y][x + square_size] == '#' and grid[y + square_size][x] == '#' and grid[y + square_size][x + square_size] == '#'

grid = [list(line) for line in content.splitlines()]

square_size = 2
total = 0

while square_size <= len(grid) and square_size <= len(grid[0]):
    x = 0
    y = 0
    for y in range(len(grid) - square_size + 1):
        for x in range(len(grid[0]) - square_size + 1):
            if check_pos(grid, x, y, square_size):
                total += 1
    square_size += 1

print(total)
