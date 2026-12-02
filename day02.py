
data = open('data02.txt')

order = ["r","o","y","g","b","v","r","o","y","g","b","v"]

state = "r"
steps = 0
for line in data:
    for char in line:
        state_i = order.index(state)
        steps += order[state_i+1:].index(char)+1
        state = char
    break

print(steps)


# Part 2


data = open('data02.txt')

order = ["r","o","y","g","b","v","r"]

counts = {"r":0,"o":0,"y":0,"g":0,"b":0,"v":0}

steps = 0
for line in data:
    for char in line:
        counts[char] += 1
    break

travel = 0
order.reverse()
for char in order[:-1]:
    if counts[char]:
        steps += travel
        travel = 5
    else:
        travel += -1
    
    for i in range(counts[char]-1):
        steps += 6
    
print(steps+6)