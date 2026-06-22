#bai1
def snippet_1(n):
    total = 0 # 1 phép gán
    for i in range(n): # lặp n lần
        total = total + 1
    return total
# Độ phức tạp: O(n).
# Giải thích: vòng lặp for chạy n lần, mỗi lần thực hiện 1 phép cộng. 
def snippet_2(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count
# Độ phức tạp: O(n^2).
# Giải thích: vòng lặp for bên ngoài chạy n lần, mỗi lần vòng lặp for bên trong cũng chạy n lần, tổng cộng là n * n = n^2 lần thực hiện phép cộng.
def snippet_3(n):
    steps = 0
    while n > 0:
        n = n // 2
        steps += 1
    return steps
# Độ phức tạp: O(log n).
# Giải thích: trong mỗi lần lặp while, n được chia cho 2, vì vậy số lần lặp là số lần chia dôi n về 1, tức là log2(n).
def constant_work():
    x = 1
    y = 2
    z = x + y
    return z
# Độ phức tạp: O(1).
def snippet_4(n):
    for i in range(n):
        constant_work()
# Độ phức tạp: O(n).
# Giải thích: vòng lặp for chạy n lần, mỗi lần gọi hàm constant_work() có độ phức tạp O(1), tổng cộng là O(n) * O(1) = O(n).

#bai2
def snippet_5(n):
    total = 0
    for i in range(n):
        for j in range(i):
            total += 1
    return total
# Độ phức tạp: O(n^2).
# Giải thích: vòng lặp for bên ngoài chạy n lần, và trong mỗi lần lặp i, vòng lặp for bên trong chạy i lần. Tổng số lần thực hiện phép cộng là 0+1+2+...+(n-1) = n(n-1)/2, do đó độ phức tạp là O(n^2).
def snippet_6(n):
    k = 1
    total = 0
    while k < n:
        for i in range(n):
            total += 1
        k = k * 2
    return total   
# Độ phức tạp: O(n log n).
# Giải thích: số vòng lặp while là log2(n) vì k được nhân đôi mỗi lần, và trong mỗi vòng lặp while, vòng lặp for chạy n lần, tổng cộng là O(n) * O(log n) = O(n log n).
def snippet_7(arr):
    count = 0
    for x in arr:
        if x in arr: # kiểm tra x có trong arr
            count += 1
    return count
# Độ phức tạp: O(n^2).
# Giải thích: vòng lặp for chạy n lần, và trong mỗi lần lặp, phép kiểm tra "x in arr" cũng chạy n lần (do phải duyệt qua arr để tìm x), tổng cộng là O(n) * O(n) = O(n^2).
def snippet_8(arr):
    s = set(arr)
    count = 0
    for x in arr:
        if x in s:
            count += 1
    return count
# Độ phức tạp: O(n).
# Giải thích: việc chuyển đổi danh sách thành tập hợp (set) có độ phức tạp O(n), vòng for lặp n lần, và sau đó phép kiểm tra "x in s" có độ phức tạp O(1), tổng cộng là O(n)+O(n)*O(1) = O(n).

#bai3
#code ban đầu O(n^2))
# Giải thích: Đoạn code sử dụng hai vòng lặp lồng nhau để kiểm tra tất cả các cặp phần tử trong mảng, dẫn đến độ phức tạp O(n^2).
def two_sum_quadratic(arr, target):
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] + arr[j] == target:
                return (i, j)
    return None

#code tối ưu O(n)
def two_sum_linear(arr, target):
    seen = {}
    for i in range(len(arr)):
        complement = target - arr[i]
        if complement in seen:
            return (seen[complement], i)
        seen[arr[i]] = i
    return None

import time
import random
arr = list(range(100000))
random.shuffle(arr)
target = arr[123] + arr[9876]
start = time.time()
print('O(n):', two_sum_linear(arr, target))
print("O(n) time:", time.time() - start)
start = time.time()
print('O(n^2):', two_sum_quadratic(arr, target))
print("O(n^2) time:", time.time() - start)