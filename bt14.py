def cocktail_shaker_sort(a):
    n = len(a)
    left, right = 0, n - 1
    while left < right:
        da_doi_cho = False
        # Quét từ trái sang phải
        for i in range(left, right):
            if a[i] > a[i+1]:
                a[i], a[i+1] = a[i+1], a[i]
                da_doi_cho = True
        right -= 1
        # Quét từ phải sang trái
        for i in range(right, left, -1):
            if a[i] < a[i-1]:
                a[i], a[i-1] = a[i-1], a[i]
                da_doi_cho = True
        left += 1
        if not da_doi_cho:
            break
    return a

print(cocktail_shaker_sort([5,1,4,2,8]))
# Kết quả: [1,2,4,5,8]
