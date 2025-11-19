A = int(input("Enter number: "))
temp = A
rev = 0

while A > 0:
    digit = A % 10
    rev = rev * 10 + digit
    A //= 10

if rev == temp:
    print("Yes")
else:
    print("No")
