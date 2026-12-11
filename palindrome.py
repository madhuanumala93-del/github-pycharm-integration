num = input("Enter a number: ")

reverse_num = num[::-1]

if num == reverse_num:
    print(num, "is a palindrome")
else:
    print(num, "is not a palindrome")