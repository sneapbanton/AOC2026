from collections import defaultdict
import operator
data = open('data01.txt')

count = defaultdict(lambda: 0)
for line in data:
    numb = int(line)
    count[numb] += 1

prod = 1
for i, key in enumerate(sorted(count.items(), key=operator.itemgetter(1), reverse=True)):
    print(key[0])
    prod = prod * key[0]
    if i == 2:
        break

print(prod)

# Part 2

from collections import defaultdict
import operator
data = open('data01.txt')

count = defaultdict(lambda: 0)
for line in data:
    numb = int(line)
    count[numb] += 1

prod = 1
for i, key in enumerate(sorted(count.items(), key=operator.itemgetter(1), reverse=False)):
    print(key[0])
    prod = prod * key[0]
    if i == 2:
        break

print(prod)