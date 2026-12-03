num = int(input("Enter a number: "))
total = 0

if num == 0:
    print('Your number cannot be 0.')
else: 
    while num > 0:
        digit = num % 10
        total += digit
        num = num // 10
    
    print(total)
