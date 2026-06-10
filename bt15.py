def bubble_sort_multi(a):
    n = len(a)
    for i in range(n-1):
        swapped = False
        for j in range(n-1-i):
            # So sánh theo điểm giảm dần, nếu bằng thì theo tên tăng dần
            if (a[j][1] < a[j+1][1]) or (a[j][1] == a[j+1][1] and a[j][0] > a[j+1][0]):
                a[j], a[j+1] = a[j+1], a[j]
                swapped = True
        if not swapped:
            break
    return a

print(bubble_sort_multi([('An',8),('Ba',9),('Cu',8)]))
# [('Ba',9), ('An',8), ('Cu',8)]
