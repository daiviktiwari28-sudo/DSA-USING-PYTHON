"""arr = [1, 1, 2, 2, 3, 4, 4]

# Expected output: [1, 2, 3, 4]
def remove_duplicates(arr):
    for i in range (len (arr)-1):
        if arr[i] == arr[i+1]:
            arr.remove(arr[i+1])
    return arr

print(remove_duplicates(arr))
 this changes the arr while in a loop which can cause unexpected behavior. A better approach would be to 
create a new list to store unique elements or use a set. Here's an improved version of the function:"""

arr = [1, 1, 2, 2, 3, 4, 4]

def remove_duplicates(arr):
    single = []
    for   i in range(len(arr)):
        if arr[i] not in single:
            single.append(arr[i])
    return single
print(remove_duplicates(arr))


"""arr = [1, 1, 2, 2, 3, 4, 4]

def remove_duplicates(arr):
    single = []
    for   i in range(len(arr)-1):
        if arr[i] == arr[i+1]:
            single.append(arr[i])
    return single

print(remove_duplicates(arr))
but this would not append the one which is not repeated lik e3 in this case"""