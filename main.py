import random
a = random.randint(1,10)
while True:
    b = int(input())
    if b == a:
        print("yes")
        break
    else:
        if a > b:
            print("больше")
        else:
            print("меньше0")
        print("no")

