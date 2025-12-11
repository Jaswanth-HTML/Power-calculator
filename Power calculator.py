num = int(input("Enter number: "))

for i in range(1, 11):
    power = num ** i
    print("%d to the power of %d = %d" %(num, i, power))