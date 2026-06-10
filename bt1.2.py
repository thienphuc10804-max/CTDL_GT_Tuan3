#bubble sort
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

arr = [60, 32, 15, 12, 52, 71, 90, -1, -10, -30, -155, 75]
bubble_Sort(arr)

print("mang duoc sap xep la:")
for i in range(len(arr)):
    print(arr[i], end=" ")
#input la cho 1 mang gom cai so nguyen vao khong theo thu tu sau do dung thuat toan bubble sort de sap xep lai thu tu tnag dan 
#output cho ra 1 mang gom cac so nguyen da duoc sap xep sau khi dung thuat toan bubble sort va vong lap for if 