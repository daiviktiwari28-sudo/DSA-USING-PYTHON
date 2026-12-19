arr = [0, 1, 0, 3, 12]
def move_zeroes(arr):
    nonzero = 0
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[nonzero] = arr[i]
            nonzero += 1

    for i in range(nonzero, len(arr)):
        arr[i] = 0
    return arr

print(move_zeroes(arr))