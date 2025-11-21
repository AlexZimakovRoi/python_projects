def summTwoNumber(arr, target):
    for i in range(len(arr) - 1):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                print(f"indexes {i}, {j}. Summ - {arr[i]} + {arr[j]} = {arr[i] + arr[j]}")

summTwoNumber([1,3,4,5,7,2,1,2,4,2,1,2,5,5], 10)