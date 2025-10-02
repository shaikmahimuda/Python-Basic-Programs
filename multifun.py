def fun1(x):
    return x + 2
def fun2(x):
    return fun1(x) * 2
print("Trace example output:", fun2(5))
print("Trace example output:", fun1(10))  