from collections import defaultdict

data = open('data04.txt')
summ = 0
for line in data:
    chars = list(line)
    if chars[-1] == "\n":
        chars = chars[:-1]

    if len(chars) == 1:
        summ += 1
        continue

    for i in range(1,len(chars)+1):
        conflicts = defaultdict(lambda: [])
        for j in range(len(chars)):
            conflicts[j%i].append(chars[j])
        correct = True
        for val in conflicts.values():
            if len(set(val)) == 1 or (len(set(val)) == 2 and "?" in set(val)):
                continue
            else:
                correct = False
                break
        if correct:
            summ += i
            break  
print(summ)


# Part 2

from collections import defaultdict

data = open('data4.txt')
summ = 0
long_line = ""
for line in data:
    chars = list(line)
    if chars[-1] == "\n":
        long_line += line[:-1]
    else:
        long_line += line

chars = long_line

for i in range(1,len(chars)+1):
    correct = True
    conflicts = defaultdict(lambda: set())
    for j in range(len(chars)):
        charset = conflicts[j%i]
        charset.add(chars[j])
        if len(charset) > 2:
            correct = False
            break
    if not correct:
        continue
    
    for val in conflicts.values():
        if len(val) == 1 or (len(val) == 2 and "?" in val):
            continue
        else:
            correct = False
            break
    if correct:
        summ += i
        break  
print(summ)
