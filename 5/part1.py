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
    
    if not current_total:
        current_total = '0'

    match op:
        case 'append':
            if current_total != '0':
                return current_total + args[0]
            return args[0]
        case '/':
            return str(int(current_total) // int(args[0]))
        case '*':
            return str(int(current_total) * int(args[0]))
        case '->':
            return current_total.replace(args[0], args[1])
        case 'bksp':
            return current_total[:-1]
        case 'oct':
            return format(int(current_total), 'o')

buttons = [parse_raw_button(b) for b in raw_buttons]
unique_numbers = set()

def dfs(current_total, depth):
    if not current_total:
        current_total = '0'

    unique_numbers.add(current_total)

    if depth == 3:
        return
    
    for button in buttons:
        dfs(apply_press(current_total, button), depth + 1)

dfs('0', 0)

print(sum([int(s) for s in unique_numbers]))
