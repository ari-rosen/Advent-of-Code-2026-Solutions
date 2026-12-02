content = ""
with open('in.txt', 'r') as file:
    content = file.read().strip()

pattern = ['r', 'o', 'y', 'g', 'b', 'v']

distance = 1
index = 1

new_content = []

while content:
    current_step = new_content[-1] if new_content else 'r'
    ideal_distance = 6
    found = False

    while ideal_distance > 0:
        index = (pattern.index(current_step) + ideal_distance) % len(pattern)

        if content.find(pattern[index]) != -1:
            new_content.append(pattern[index])
            content = content.replace(pattern[index], "", 1)
            found = True
            break
        else:
            ideal_distance -= 1
            
    if not found:
        break

new_content = "".join(new_content)

for next_waypoint in new_content:
    if next_waypoint == pattern[index]:
        index = (index + 1) % len(pattern)
        distance += 1

    while pattern[index] != next_waypoint:
        index = (index + 1) % len(pattern)
        distance += 1

print(distance)
