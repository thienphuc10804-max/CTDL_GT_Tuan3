def dem_so_luot_bubble_sort(arr):
    n = len(arr)
    dem_so_luot = 0  
    
    for i in range(n - 1):
        dem_so_luot += 1   
        
        swapped = False  
        
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                  
                
        
        if not swapped:
            break
    
            
    return  arr,dem_so_luot



a = [2, 1, 3, 4]
print("Mảng ban đầu:")
print(a)
    
mang_da_xep, ket_qua_luot = dem_so_luot_bubble_sort(a)
    
print("\nMảng sau khi sắp xếp:")
print(mang_da_xep)
    
print(f"\nSố lượt bubble sort cần thiết: {ket_qua_luot} lượt")