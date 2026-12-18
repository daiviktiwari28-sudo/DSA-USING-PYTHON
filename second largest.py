arr = [12, 35, 1, 10, 34, 1]

# Find the second largest element
largest = arr[0]
second_largest = arr[0]
for num in arr:
    if num > largest:
       second_largest = largest
       largest = num
    elif num >  second_largest and num < largest:
        second_largest = num   

print("Second largest element:", second_largest)