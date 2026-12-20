arr = [1, 2, 3, 1]

def contains_duplicate(arr):
    new = []

    for i in arr:
        if i in new:
            return True

        new.append(i)

    return False

print(contains_duplicate(arr))