"""
Recurrence Relations
---------------------------------------
Recurrence Relation ek equation hai jo batati hai ki ek recursive
algorithm ka time (T(n)) chote sub-problems ke time se kaise bana hai.

Yahan 4 common recurrence relations hain:

  1. Factorial:       T(n) = T(n-1) + O(1)         -> Solution: O(n)
  2. Binary Search:    T(n) = T(n/2) + O(1)         -> Solution: O(log n)
  3. Merge Sort:        T(n) = 2*T(n/2) + O(n)       -> Solution: O(n log n)
  4. Fibonacci (naive): T(n) = T(n-1) + T(n-2) + O(1) -> Solution: O(2^n)

Har function mein hum operations COUNT karte hain, taaki dekh sake ki
actual count formula se match karta hai ya nahi.
"""

import math


# ---------------------------------------------------------
# 1. Factorial -> T(n) = T(n-1) + O(1)  =>  O(n)
# ---------------------------------------------------------
def factorial_count_ops(n):
    if n <= 1:
        return 1, 1                      # (result, operation_count)
    result, ops = factorial_count_ops(n - 1)
    return n * result, ops + 1           # +1 operation is call ke liye


# ---------------------------------------------------------
# 2. Binary Search -> T(n) = T(n/2) + O(1)  =>  O(log n)
# ---------------------------------------------------------
def binary_search_count_ops(arr, target, low=0, high=None):
    if high is None:
        high = len(arr) - 1

    if low > high:
        return -1, 1

    mid = (low + high) // 2
    if arr[mid] == target:
        return mid, 1
    elif arr[mid] < target:
        idx, ops = binary_search_count_ops(arr, target, mid + 1, high)
    else:
        idx, ops = binary_search_count_ops(arr, target, low, mid - 1)

    return idx, ops + 1


# ---------------------------------------------------------
# 3. Merge Sort -> T(n) = 2T(n/2) + O(n)  =>  O(n log n)
# ---------------------------------------------------------
op_counter = {"count": 0}     # global counter merge sort ke operations ke liye

def merge_sort_count_ops(arr):
    op_counter["count"] += len(arr)      # merge step O(n) hai
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort_count_ops(arr[:mid])    # T(n/2)
    right = merge_sort_count_ops(arr[mid:])   # T(n/2)

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ---------------------------------------------------------
# 4. Fibonacci (naive) -> T(n) = T(n-1) + T(n-2) + O(1)  =>  O(2^n)
# ---------------------------------------------------------
def fibonacci_count_ops(n):
    if n <= 1:
        return n, 1
    val1, ops1 = fibonacci_count_ops(n - 1)
    val2, ops2 = fibonacci_count_ops(n - 2)
    return val1 + val2, ops1 + ops2 + 1


# ---------------------------------------------------------
# Demo: Actual operation count vs Formula se predicted count
# ---------------------------------------------------------
if __name__ == "__main__":

    print("=" * 60)
    print("1. Factorial: T(n) = T(n-1) + O(1)  =>  O(n)")
    print("=" * 60)
    for n in [5, 10, 20]:
        _, ops = factorial_count_ops(n)
        print(f"n={n:<5} actual_ops={ops:<10} formula(n)={n}")

    print("\n" + "=" * 60)
    print("2. Binary Search: T(n) = T(n/2) + O(1)  =>  O(log n)")
    print("=" * 60)
    for size in [16, 1024, 1000000]:
        arr = list(range(size))
        _, ops = binary_search_count_ops(arr, size - 1)
        print(f"n={size:<10} actual_ops={ops:<8} formula(log2 n)={math.log2(size):.1f}")

    print("\n" + "=" * 60)
    print("3. Merge Sort: T(n) = 2T(n/2) + O(n)  =>  O(n log n)")
    print("=" * 60)
    for size in [8, 64, 512]:
        op_counter["count"] = 0
        arr = list(range(size, 0, -1))
        merge_sort_count_ops(arr)
        formula = size * math.log2(size)
        print(f"n={size:<8} actual_ops={op_counter['count']:<10} formula(n log n)={formula:.1f}")

    print("\n" + "=" * 60)
    print("4. Fibonacci (naive): T(n) = T(n-1) + T(n-2) + O(1)  =>  O(2^n)")
    print("=" * 60)
    for n in [5, 10, 15]:
        _, ops = fibonacci_count_ops(n)
        print(f"n={n:<5} actual_ops={ops:<10} formula(~2^n)={2**n}")
