
data = open('data05.txt')
for line in data:
    buttons = line.split(" ")

buttons.append("[.]")

combs = []
for b1 in buttons:
    for b2 in buttons:
        for b3 in buttons:
            combs.append(b3+" "+b2+" "+b1)

def solver(numb: int, commands:str):
    if not commands:
        return numb
    
    action = commands.split(" ")[0]
    new_command = commands[commands.index(" ")+1:] if action != commands else ""
    new_num = solver(numb, new_command)
    action = action[1:-1]
    if "oct" in action:
        new_num = int(f"{new_num:o}")
    elif "->" in action:
        a,b = action.split("->")
        new_num = int(str(new_num).replace(a,b))
    elif "bksp" in action:
        new_num = int(str(new_num)[:-1]) if len(str(new_num)) > 1 else 0
    elif "*" in action:
        new_num = new_num*int(action[1:])
    elif "/" in action:
        new_num = new_num//int(action[1:])
    elif "." in action:
        pass
    else:
        new_num = int(str(new_num)+action)
    return new_num


numms = set()
for comb in combs:
    num = solver(0, comb)
    numms.add(num)

print(sum(numms))

# Part 2

data = open('data05.txt')
for line in data:
    buttons = line.split(" ")

nums = set()
queue = [0]
def solver(numb: int):
    nums.add(numb)
    for action in buttons:
        action = action[1:-1]
        new_num = numb
        if "oct" in action:
            if new_num == 0:
                continue
            new_num = int(f"{new_num:o}")
        elif "->" in action:
            if new_num == 0 and "0" not in action:
                continue
            a,b = action.split("->")
            new_num = int(str(new_num).replace(a,b))
        elif "bksp" in action:
            if new_num == 0:
                continue
            new_num = int(str(new_num)[:-1]) if len(str(new_num)) > 1 else 0
        elif "*" in action:
            if new_num == 0:
                continue
            new_num = new_num*int(action[1:])
        elif "/" in action:
            if new_num == 0:
                continue
            new_num = new_num//int(action[1:])
        else:
            new_num = int(str(new_num)+action)

        if new_num > 9999:
            continue

        if new_num not in nums:
            queue.append(new_num)
        else:
            continue
    return nums

while queue:
    n = queue.pop(0)
    solver(n)
print(sum(nums))