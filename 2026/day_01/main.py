import math

with open("input.txt", "r") as dummy:
    lines = dummy.readlines()

    cleaned = []

    for l in lines:
        cleaned.append(int(l))

    occurence = {}

    for i in cleaned:
        if i not in occurence:
            occurence[i] = 1
        else:
            occurence[i] += 1

    top3 = sorted(occurence.items(), key=lambda kv: kv[1], reverse=True)[-3:]
    print(top3)

    nums = []
    for i in top3:
        nums.append(i[0])

    print(math.prod(nums))
