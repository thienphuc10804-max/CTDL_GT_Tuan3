def bubble_sort_count(a):
    n = len(a)
    swaps = 0
    for i in range(n-1):
        for j in range(n-1-i):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                swaps += 1
    return a, swaps

arr = [2,3,1]
sorted_arr, swap_count = bubble_sort_count(arr)
print("Kết quả:", sorted_arr, "Số swap:", swap_count)
