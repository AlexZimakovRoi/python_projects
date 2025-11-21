alf = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000
}

def rimToArabNum(s):
    res = 0

    for i in range(len(s) - 1):
        if alf[s[i]] >= alf[s[i + 1]]:
            res += alf[s[i]]
        else:
            res -= alf[s[i]]
    res += alf[s[len(s) - 1]]

    return res

print(rimToArabNum("MCMXCIV"))