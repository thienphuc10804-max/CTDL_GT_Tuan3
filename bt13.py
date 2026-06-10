def bubble_sort_trace(a):
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if a[j][0] > a[j+1][0]:   # so sánh theo khóa
                a[j], a[j+1] = a[j+1], a[j]
                swapped = True
                print("Hoán đổi:", a)
        if not swapped:
            break
    return a

# Ví dụ minh họa
pairs = [(2,'a'), (1,'b'), (2,'c')]
print("Ban đầu:", pairs)
result = bubble_sort_trace(pairs)
print("Kết quả cuối:", result)
