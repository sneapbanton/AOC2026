
data = open('data08.txt')

chars = []
line = next(data)
line = line.strip().split(": ")[1]
chars = list(line)
line = next(data)
start = int(line.strip().split(": ")[1])
line = next(data)
desired_length = int(line.strip().split(": ")[1])

i = 0
while len(chars) < start+desired_length:
    new_chars = chars[i:(2*i)+1]
    for j in range(len(new_chars)):
        chars.append(new_chars[-j-1])
    i += 1

print("".join(chars[start-1:start+desired_length-1]))


# Part 2

data = open('data08.txt')

chars = []
line = next(data)
line = line.strip().split(": ")[1]
chars = list(line)
line = next(data)
start = int(line.strip().split(": ")[1]) + 100000000000000 - 1
line = next(data)
desired_length = int(line.strip().split(": ")[1])

char_map = {x:x for x in range(len(chars))}
i = 0
summ = len(chars)
while summ < start+desired_length:
    for j in range(i+1):
        char_map[summ+i-j] = char_map[i+j]
    summ += i
    i += 1

#print("".join(chars[start:start+desired_length]))