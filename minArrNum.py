def minArrNum(arr):
    min_a = arr[0]
    k = 0

    for i in range(0, len(arr), 1):
        if arr[i] <= min_a:
            min_a = arr[i]
            k = i

    return print(f"index - {k}, num - {min_a}")

minArrNum([1,23,21,23,432,324,-21, 32,3])