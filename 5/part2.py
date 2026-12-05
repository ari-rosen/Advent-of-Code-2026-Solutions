from collections import deque

content = ""

with open('in.txt', 'r') as file:
    content = file.read()

raw_buttons = [button.strip('[]') for button in content.split()]

def parse_raw_button(button):
    if '->' in button:
        args = button.split('->')
        return ('->', [a.strip() for a in args])

    if button[0] in "*/":
        return (button[0], [button[1:]])

    if button.isalpha():
        return (button, [])

    return ('append', [button])

def apply_press(current_total, current_button):
    op, args = current_button
    
    new_total = '0'
    match op:
        case 'append':
            if current_total != '0':
                new_total = current_total + args[0]
            else:
                new_total = args[0]
        case '/':
            new_total = str(int(current_total) // int(args[0]))
        case '*':
            new_total = str(int(current_total) * int(args[0]))
        case '->':
            new_total = current_total.replace(args[0], args[1])
        case 'bksp':
            new_total = current_total[:-1]
        case 'oct':
            new_total = format(int(current_total), 'o')
    
    if not new_total:
        new_total = '0'

    new_total = str(int(new_total))
    if len(new_total) > 4:
        return (False, current_total)
    else:
        return (True, new_total)

buttons = [parse_raw_button(b) for b in raw_buttons]
unique_numbers = set()


def bfs():
    queue = deque(['0'])
    unique_numbers.add('0')
   
    while queue:
        current_total = queue.popleft()

        for button in buttons:
            changed, new_total = apply_press(current_total, button)

            if changed and new_total not in unique_numbers:
                unique_numbers.add(new_total)
                queue.append(new_total)
bfs()

print(sum([int(s) for s in unique_numbers]))
