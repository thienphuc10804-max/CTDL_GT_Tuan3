def bubble_Sort(arr):
    n = len(arr)  # độ dài của arr
    swapped = False
    for i in range(n-1):
        for j in range(0, n-i-1):
            if arr[j] > arr[j + 1]:
                swapped = True
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                # hoán đổi
        if not swapped:
            return

arr = ['b', 'a', 'c', 'd']
bubble_Sort(arr)

print("mang duoc sap xep la:")
for i in range(len(arr)):
    print(arr[i], end=" ")