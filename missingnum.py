arr = [3, 0, 1]


def missing(arr):
    n = len(arr)
    total_sum = n * (n + 1) // 2
    arr_sum = sum(arr)
    return total_sum - arr_sum

print(missing(arr))

#used basic math to find missing no