num = int(input("Enter a number: "))

temp = num
digits = len(str(num))
total = 0

if num < 0:
    print("Negative numbers are not Armstrong numbers")
else:
    while temp > 0:
        digit = temp % 10
        total = total + digit ** digits
        temp = temp // 10

    if total == num:
        print(num, "is an Armstrong number")
    else:
        print(num, "is not an Armstrong number")
