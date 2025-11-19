N = int(input("Enter number: "))
count = 0
while N > 0:
    count += 1
    N //= 10
print(count)
