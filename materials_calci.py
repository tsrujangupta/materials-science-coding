material = input("enter material name :")

mass  =  float(input("enter mass(g):"))
volume = float(input("enter volume(cm3):"))
   
def calculate_density(mass,volume):
    return mass/volume

density = mass/volume
def classify_density(density):
    if density > 7:
        return"HIGH" 
    elif density >= 3:
        return "Medium"
    else:
        return "low"

if volume<=0: 
    print("error")
else:
    print("material =", material)
    print(f"density ={ density :.2f} g/cm3")
    category = classify_density(density)
    print("density category:", category)    


for sample in range(3):
    print("Sample number:", sample + 1)
