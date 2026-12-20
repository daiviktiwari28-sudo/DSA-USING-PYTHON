arr = [2, 7, 11, 15]
target = 9

def twosum(arr, target):
    seen = []

    for i in range(len(arr)):
        num = arr[i]
        reqd = target - num

        if reqd in seen:
            return [arr.index(reqd), i]

        seen.append(num)

    return None

print(twosum(arr, target))

