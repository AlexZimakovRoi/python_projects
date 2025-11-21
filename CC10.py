def CC10(num, k):
    res = ""

    while num != 0:
        temp = num % k
        num = num // k
        res += str(temp)

    return print(res[::-1])

CC10(int(input("Число:\n")), int(input("В какую:\n")))

def CCN(num, k):
    res = 0

    for i in range(0, len(num)):
        res += int(num[i]) * (int(k) ** i)

    return print(res)

CCN(input("Число:\n")[::-1], input("Из какой:\n"))