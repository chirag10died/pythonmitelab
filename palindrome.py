num = int(input("Enter the number:"))
total = num
rev = 0

while num != 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

if total == rev:
    print("Palindrome")
else:
    print("Not a Palindrome")