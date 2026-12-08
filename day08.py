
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
start = int(line.strip().split(": ")[1]) + 100000000000000
line = next(data)
desired_length = int(line.strip().split(": ")[1])

def find_orig_index(p):
    Lk = len(chars)
    k = 0
    while Lk < p:
        Lkl = Lk
        k += 1
        Lk = len(chars) + (k*(k+1)//2)

    previous_p = 2*(k) + Lkl - p
    return previous_p

chars_i = [start+i for i in range(desired_length)]
while True:
    under_seed = True
    new_chars_i = []
    for i in range(len(chars_i)):
        char_i = chars_i[i]
        if char_i > len(chars):
            new_chars_i.append(find_orig_index(char_i))
            under_seed = False
        else:
            new_chars_i.append(char_i)
    if under_seed:
        break
    chars_i = new_chars_i

print("".join(chars[x-1] for x in chars_i))
