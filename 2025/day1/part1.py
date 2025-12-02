arr = [i for i in range(0, 100)]
index = 50
result = 0
arr = []
with open("file.txt", 'r') as f:
    content = f.read()
    arr = content.split()

# print(len(arr))

for val in arr:
    ltr, no = val[:1], int(val[1:])
    if(ltr == 'L'):
        index -= no
    else:
        index += no
    q, index = divmod(index, 100)
    if index == 0:
        result += 1

##    print(f"val: {val}, index: {index}, result: {result}")


print(result)
