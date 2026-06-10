def bubble_Sort_count_compare(arr):
    n = len(arr)  # độ dài của arr
    count_compare =0
    for i in range(n-1):
        
        for j in range(0, n-i-1):
            if arr[j] > arr[j + 1]:
                count_compare += 1
                
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                # hoán đổi
    return count_compare
       

arr = [5,1,4,3,2]
count_compare=bubble_Sort_count_compare(arr)

print("mang duoc sap xep la:")
for i in range(len(arr)):
    print(arr[i], end=" ")
print(f"Tong so lan so sanh la: {count_compare} lan")
