# num = int(input("Enter a number? "))

# while num != 1:
#     if num % 2 == 0:
#         num = num // 2
#         # print(num)
#     else:
#         num = num * 3 + 1
#         # print(num)

# print(num)

# -----------------------------------

# counter = 1 
# sum = 0
# while counter < 5:
#     print(counter)
#     sum += counter
#     counter+=1

# print(sum)

# sum = 0

# for i in range(5):
#     print(i)
#     sum += i

# print(sum)

# -----------------------------------

# counter = 5

# while counter <= 10:
#     print(counter, end=" ")
#     counter += 1

num = int(input("Enter a number? "))
i = 1
ans= 1

while i < num:
    i += 1
    ans = ans * i

print(ans)