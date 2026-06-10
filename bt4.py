def bubble_Sort(arr):
    n = len(arr)  # độ dài của arr
    swapped_count =0
    for i in range(n-1):
        swapped=False
        for j in range(0, n-i-1):
            if arr[j] > arr[j + 1]:
                swapped_count += 1
                swapped = True
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                # hoán đổi
        if not swapped:
            break
    return swapped_count

arr = [5,1,4,3,2]
swapped_count=bubble_Sort(arr)

print("mang duoc sap xep la:")
for i in range(len(arr)):
    print(arr[i], end=" ")
print(f"Tong so lan hoan doi la: {swapped_count} lan")



