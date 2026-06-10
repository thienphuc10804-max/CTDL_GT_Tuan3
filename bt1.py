def bubble_sort(a):
    n = len(a)
    for i in range(n - 1):
        swap = False
        for j in range(n - 1 - i):        # bỏ qua phần đuôi đã cố định
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap = True
        if not swap:
            break                # dừng sớm khi đã sắp xếp xong
        
        return a
        
a=[5,1,4,2,8]
bubble_sort(a)
print('mang sau dung mot luot duyet la')
print(a)

