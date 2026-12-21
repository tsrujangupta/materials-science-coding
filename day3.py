material = "aluminium"
mass = 540
volume= 30
density = mass/volume
print(f"Material:{material}")
print(f"Mass:{mass}g")
print(f"Volume:{volume}cm3")
print(f"Density:{density:.3f} g/cm3")


hardness = [200,100,20,30,57]

print(hardness)
print(hardness[0])
print(hardness[3])
print(len(hardness))

hardness = [200,100,20,30,57]

hardness[2] = 38

hardness.append(300)

print(hardness)
print("No of. Samples  :",len(hardness))
print("Max. Hardness :",max(hardness))
print("Min Hardness :", min(hardness))
print("Avg. Hardness :", sum(hardness)/len(hardness))
print(f"Avg. Hardness :, {sum(hardness)/len(hardness):.2f}")


total = 0
for value in hardness:
    total = total + value

avg = total/len(hardness)

print("Total",total)
print("Avg",avg)

for value in hardness:
    if value < 50:

        print(value)




temperature = 100

while temperature <= 1000:
    
    print(temperature)
    temperature = temperature +200


def calculate_density(mass,volume):
    density = mass/volume
    return density

result = calculate_density(540,200)
print("density :",result, "g/cm3")    

result = calculate_density(780,100)
print(result)
print(calculate_density(90,10))


def classify_density(density):
    if density >5:
       return"high density"
    else :
        return"low density"

print(classify_density(9))
print(classify_density(2))



def classify_density(density):
    if density > 7:
        return"high"
    elif density>= 3:
        return"medium"
    else :
        return"low"


print(classify_density(9))    
print(classify_density(2))
print(classify_density(4))