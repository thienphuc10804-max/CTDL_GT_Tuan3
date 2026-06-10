def bubble_Sort_last_elemant(a):
    gia_tri_lon_nhat = a[n-1]
    for i in range(n-1):
        if a[i]>gia_tri_lon_nhat:
            return a[i]
arr = [5,1,4,3,2]
n = len(arr)
print("gia_tri_lon_nhat la:",bubble_Sort_last_elemant(arr))