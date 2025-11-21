def summFourNum(li, t):
    res = []
    for x in range(len(li) - 3):
        for y in range(x + 1, len(li) - 2):
            for z in range(y + 1, len(li) - 1):
                for w in range(z + 1, len(li)):
                    if ((li[x] + li[y] + li[z] + li[w] == t) and (sorted([li[x], li[y], li[z], li[w]]) not in res)):
                        res.append(sorted([li[x], li[y], li[z], li[w]]))
    return res

print(summFourNum([2,3,4,45,23,2,2,1,2,4,54,2,2,12,1,3,5,6,7,9,0,2], 15))