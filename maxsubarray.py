arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
maz = []
for i in range(len(arr)):
    cursum = 0
    for j in range(i, len(arr)):
        cursum = cursum + arr[j]
        maz.append(cursum)
print(max(maz))