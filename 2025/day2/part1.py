arr = []

with open('file.txt', 'r') as f:
    contents = f.read()
    arr = contents.split(',')

# print(len(arr))
# print(arr)

result = 0

for r in arr:
    left, right = r.split('-')
    L = int(left)
    R = int(right)

    for length in range(len(left), len(right) + 1):
        if length % 2 != 0:
            continue
        
        half = length // 2
        start = 10**(half - 1)
        end = 10**half

        for prefix in range(start, end):
            candidate = int(str(prefix) * 2)
            if L <= candidate <= R:
                result += candidate

print(result)