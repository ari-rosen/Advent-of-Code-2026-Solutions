from typing import Counter

content = ""
with open('in.txt', 'r') as file:
    content = file.read()

numbers = content.splitlines()

counter = Counter(numbers)

product = 1;
for num, _ in counter.most_common()[-3:]:
    product *= int(num)

print(product)

