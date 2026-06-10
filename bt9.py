def bubble_sort_toi_uu(arr):
    n = len(arr)
    so_lan=0
    for i in range(n - 1):
        swapped = False  
        
        
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True  
                so_lan +=1
                
        
        if not swapped:
            break
            
    return arr , so_lan
arr=[5,1,4,2,8]
print('mảng ban đầu')
print(arr)
so_lan = bubble_sort_toi_uu(arr)

    
print("\nMảng sau khi sắp xếp tối ưu:")

print(f"Tổng số lần đếm lượt rồi dừng: {so_lan} lượt rồi dừng")

