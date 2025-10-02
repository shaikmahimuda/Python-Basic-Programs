num = int(input("Enter a number: "))
temp = num
cubes = 0
while temp > 0:
    digit = temp % 10
    cubes += digit ** 3
    temp //= 10
if num == cubes:
    print(f"{num} is an Armstrong number")
else:
    print(f"{num} is Not an Armstrong number")
