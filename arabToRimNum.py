alf = {
    1: "I",
    4: "IV",
    5: "V",
    9: "IX",
    40: "XL",
    50: "L",
    90: "XC",
    100: "C",
    400: "CD",
    500: "D",
    900: "CM",
    1000: "M"
}

def arabToRimNum(num):
    keys = list(alf.keys())
    pos = len(keys) - 1
    res = ""

    while num != 0:
        if keys[pos] <= num:
            res += alf[keys[pos]]
            num -= keys[pos]
        else:
            pos -= 1
    return print(res)

arabToRimNum(1994)