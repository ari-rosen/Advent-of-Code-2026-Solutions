content = ""

with open('in.txt', 'r') as file:
    content = file.read()

barcodes = [list(line) for line in content.splitlines()]

total_instructions = 0

for barcode in barcodes:
    for repeat_length in range(1, len(barcode) + 1):

        unfinished_pattern = barcode[:repeat_length]
        
        valid_pattern = True
        for i in range(0, len(barcode), repeat_length):
            current_instance = barcode[i:i+repeat_length]
            
            valid = True
            for j in range(len(current_instance)):
                if unfinished_pattern[j] != current_instance[j] and current_instance[j] != '?' and unfinished_pattern[j] != '?':
                    valid = False

            if not valid:
                valid_pattern = False
                break

            for j in range(len(current_instance)):
                if unfinished_pattern[j] == '?' and current_instance[j] != '?':
                    unfinished_pattern[j] = current_instance[j]

        if valid_pattern:
            total_instructions += repeat_length
            break

print(total_instructions)


