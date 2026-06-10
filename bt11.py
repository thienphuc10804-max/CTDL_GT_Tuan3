def bubble_sort_tri_tuyet_doi(arr):
    n=len(arr)
    for i in range(n-1):
        swap=False
        for j in range(0,n-i-1):
            if abs(arr[j])>abs(arr[j+1]):
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swap=True
        if not swap:
            break
    return arr
arr = [3, -2, 5, 2, -5, 1]
print("mảng ban đầu là:")
print(arr)
bubble_sort_tri_tuyet_doi(arr)


print(f"\nmảng sau khi được sắp xếp trị tuyệt đối là {bubble_sort_tri_tuyet_doi(arr)}:")


            