import numpy as np

data = open('data03.txt')

map = []
for line in data:
    line2 = line[:-1] if line[-1]=="\n" else line
    map.append(list(line2))

map = np.array(map)

counter = 0
for y in range(map.shape[0]):
    for x in range(map.shape[1]):
        if map[y,x] == "#":
            for yi in range(y+1, map.shape[0]):
                for xi in range(x+1, map.shape[1]):
                    if not xi - x == yi - y:
                        continue
                    if map[yi,x]=="#" and map[y,xi]=="#" and map[yi,xi]=="#":
                        counter += 1
print(counter)


# Part 2

data = open('data03.txt')
counter = 0
hash = set()
for y, line in enumerate(data):
    for x, char in enumerate(list(line)):
        if char == "#":
            hash.add((x,y))
    
for x1, y1 in hash:
    for x2, y2 in hash:
        dx = x2-x1
        dy = y2-y1
        if dx==0 and dy==0:
            continue
        if (x1-dy, y1+dx) in hash and (x2-dy, y2+dx) in hash:
            counter += 1

print(counter//4)
