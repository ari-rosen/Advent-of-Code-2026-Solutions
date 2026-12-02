content = ""
with open('in.txt', 'r') as file:
    content = file.read().strip()

pattern = ['r', 'o', 'y', 'g', 'b', 'v']

distance = 1
index = 1

for next_waypoint in content:
    if next_waypoint == pattern[index]:
        index = (index + 1) % len(pattern)
        distance += 1

    while pattern[index] != next_waypoint:
        index = (index + 1) % len(pattern)
        distance += 1

print(distance)
