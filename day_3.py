data = """"""
data = data.split("\n")
num_count = 12
res = []
for item in data:
    item = item.strip()
    if len(item) < num_count:
        continue
    maxx = [0]*num_count
    for i,number in enumerate(item):
        number = int(number)
        for i in range(max(0,i-len(item)+num_count),num_count):
            if number > maxx[i]:
                maxx[i] = number
                maxx[i+1:] = [0]*(num_count-i-1)
                break
    res.append(maxx)

print(sum(int("".join(map(str,item))) for item in res))
