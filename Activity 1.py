base = int(input("Enter a number: "))
exponent = int(input("Enter an exponent"))
result = 1
for i in range(exponent):
    result = result * base
print("The resut is:", result)