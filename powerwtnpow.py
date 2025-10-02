def power(x, y):
    result = 1
    for _ in range(y):
        result *= x
    return result
x, y = 2, 3
print(f"{x}^{y} =", power(x, y))