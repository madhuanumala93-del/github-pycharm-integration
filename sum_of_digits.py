num = int(input("Enter a number: "))

temp = abs(num)
total = 0

while temp > 0:
    digit = temp % 10
    total = total + digit
    temp = temp // 10

print("Sum of digits is:", total)
