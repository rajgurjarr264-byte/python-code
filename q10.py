n = int(input("Enter the number: "))

for i in range(n,0,-1):
    for j in range(1, n + 1):
        if j > n - i:
            print("*", end="")
        else:
            print("_", end="")
    print()
