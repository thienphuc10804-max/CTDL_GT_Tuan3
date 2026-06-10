def bubble_sort_theo_do_dai(arr):
    n = len(arr)
    for i in range(n - 1):
        swap = False
        for j in range(0, n - i - 1):
            # So sánh độ dài (số ký tự) của chuỗi đứng trước và chuỗi đứng sau
            if len(arr[j]) > len(arr[j + 1]):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swap = True
                
        if not swap:
            break
    return arr

# --- Phần chạy thử nghiệm với ví dụ trong ảnh ---
arr = ['abc', 'a', 'ab']
print("Mảng chuỗi ban đầu:")
print(arr)

bubble_sort_theo_do_dai(arr)

print("\nMảng chuỗi sau khi sắp xếp tăng dần theo độ dài:")
print(arr)