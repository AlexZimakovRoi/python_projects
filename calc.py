def calc():
    print("Калькулятор простейший")
    print("+ - * , ** - возведение в степень, */ - вычисление корня, exit - выйти")
    stroke = input("Запиши пример разделяя символы пробелом:\n")

    if stroke == "exit":
        return

    arr = stroke.split(" ")
    num1 = int(arr[0])
    action = arr[1]
    num2 = int(arr[2])

    if action == "+":
        print(f"{num1} + {num2} = {num1 + num2}")
    elif action == "-":
        print(f"{num1} + {num2} = {num1 - num2}")
    elif action == "/":
        if num2 == 0:
            print("Делитель не может быть 0")
        else:
            print(f"{num1} + {num2} = {num1 / num2}")
    elif action == "*":
        print(f"{num1} + {num2} = {num1 * num2}")
    elif action == "**":
        print(f"{num1} + {num2} = {num1 ** num2}")
    elif action == "*/":
        if num2 == 0:
            print("Не может быть 0")
        else:
            print(f"{num1} + {num2} = {num1 // num2}")
    else:
        print("Я тебя не понял")
    calc()


calc()