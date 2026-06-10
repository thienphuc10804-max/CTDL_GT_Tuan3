def bubble_sort_partial(a, k):
    n = len(a)
    for i in range(k):   # chỉ chạy k lượt
        for j in range(n-1-i):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
    return a

arr = [3,1,4,1,5]
print(bubble_sort_partial(arr, 2))
