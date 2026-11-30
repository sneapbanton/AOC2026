
for i in range(1, 13):
    f = open(f"day0{i}.py", "w") if i < 10 else open(f"day{i}.py", "w")
    f.write(f"\ndata = open('data0{i}.txt')") if i < 10 else f.write(f"\ndata = open('data{i}.txt')")
    f = open(f"data0{i}.txt", "w") if i < 10 else open(f"data{i}.txt", "w")