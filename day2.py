

material = "Aluminium"
mass = 540
volume = 200

density = mass/volume
weight =  mass*9.81

print("Density =",density, "g/cc"  )
print("Weight =", weight , "grams")
print( density > 2.5)
print( weight > 500)


density = 2.6
weight = 500
hardness = 400
print(density >2.59 and weight < 500.1)
print(density > 2.5 and  hardness > 150)
print(density>1.5 or  hardness < 359)

hardness = 387
hardness += 10
hardness -= 35
print(hardness)





import pandas as pd

data = {
    "carbon": [0.20, 0.35, 0.45, 0.30],
    "chromium": [1.0, 2.0, 3.0, 1.5],
    "temperature": [800, 850, 900, 820],
    "hardness": [180, 240, 310, 210]
}

df = pd.DataFrame(data)

print(df)

print(df.head())
print(df.shape)
print(df.describe())

print(df["carbon"])
print(df["hardness"]. mean())
print(df["hardness"].max())

df.to_csv("steel data.csv",index=False)
print("dataset created sucessfully")

new_data = pd.read_csv("steel data.csv")
print(new_data)


import pandas as pd
data = { "carbon" : [0.20, 0.35, None, 0.30],
 "chromium" : [1.0, 2.0, 3.0, 1.5],                                
 "temperature":[800, 850, 900, 820],
 "hardness" :[180, 240, 310, None] }

df = pd.DataFrame(data)

print(df.isnull())
print(df.isnull().sum())

print(df[df.isnull().any(axis=1)])

clean_df = df.dropna()
print(clean_df)

clean_df = df.copy()

clean_df["carbon"]=clean_df["carbon"].fillna(clean_df["carbon"].median())
clean_df["hardness"]=clean_df["hardness"].fillna(clean_df["hardness"].median())

print(clean_df)
clean_df.to_csv("steel_data_cleaned.csv", index=False)

print("cleaned data set saved sucessfully")


#material = input("Enter Material name = ")
#print("material selected =", material)

#temperature = input("Enter temp : ")
#print(type(temperature))

#temperature = float(input("enter temp :"))

#print(type(temperature))
#print("Temperature of selected material :", temperature, "K")

material = input("Enter material name: ")

mass = float(input("Enter mass (grams): "))
volume = float(input("Enter volume (cm3): "))

density = mass / volume
temperature = float(input("Enter temperature(C):"))

temperature_K = temperature + 273 
print("\n--- Material Report ---")
print("Material:", material)
print("Mass:", mass, "g")
print("Volume:", volume, "cm3")
print("Density:", density, "g/cm3")
print("Temperature", temperature_K,"K")


material = "stainless steel"

print(material.upper())
print(material.lower())
print(material.title())

print(len(material))

print(material.replace("steel"),("alloy"))
