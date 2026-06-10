def kiem_tra_k_saukhi_sapxep(arr, k):
    n = len(arr)
    
    
    for i in range(min(k, n - 1)):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        
        if not swapped:
            break

    
    da_ktra__hoantoan = True
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            da_ktra__hoantoan = False  
            break
            
    return da_ktra__hoantoan
a = [60, 32, 15, 12, 52, 71, 90, -1, -10, -30, -155, 75]
k = 12


    
ket_qua = kiem_tra_k_saukhi_sapxep(a, k)
print(f"Mảng sau {k} lượt là: {a}")
print(f"Kết quả kiểm tra (True/False): {ket_qua}")