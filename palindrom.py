def palindrom(num):
    numOrigin = num
    res = 0

    while num != 0:
        res = res * 10 + num % 10
        num = num // 10

    if numOrigin == res:
       print(True)
    else:
        print(False)
    palindrom(int(input("Num:\n")))

palindrom(int(input("Num:\n")))