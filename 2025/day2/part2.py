arr = []

with open('file.txt', 'r') as f:
    contents = f.read()
    arr = contents.split(',')

def get_repeated_in_range(left: int, right: int):
    invalid_set = set()

    left_val = int(left)
    right_val = int(right)

    left_len = len(left)
    right_len = len(right)

    for curr_len in range(left_len, right_len + 1):

        for repeat_count in range(2, curr_len + 1):
            if curr_len % repeat_count != 0:
                continue

            unit_len = curr_len // repeat_count
            start = 10 ** (unit_len - 1)
            end = 10 ** unit_len

            for prefix in range(start, end):
                s = str(prefix) * repeat_count
                num = int(s)

                if left_val <= num <= right_val:
                    invalid_set.add(num)

    return invalid_set


all_invalid = set()

for rng in arr:
    left, right = rng.split('-')

    all_invalid.update(get_repeated_in_range(left, right))

result = sum(all_invalid)
print(result)
