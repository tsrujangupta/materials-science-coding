hardness = [200,150,300,250,100]
total = 0

for value in hardness:
    total =total + value


average = total/len(hardness)
maximum = max(hardness)
minimum = min(hardness)


print("avg =", average)
print("total hardness :",total)
print("minimum :",minimum)
print("maximum :", maximum)