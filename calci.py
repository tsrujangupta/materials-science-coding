#materials_project_1
material = "Aluminium"
temparature_c = 150 #C
mass = 540 #gm
volume =  200 #cubic cm
initial_length = 200 #cm
change_temparature = 150 #K
expansion_coeffiecient = 23e6
density = mass/volume #gm/cubic cm

temparature_k = temparature_c + 273 #K

change_length = initial_length*change_temparature*expansion_coeffiecient


print("Temparature in Kelvin"  ,  temparature_k , "K")
print("Expansion" , change_length , "cm" )
print("Density", density , "gm/cubic cm" )


material = "Steel"
density = 7.8
mass = 540 #g
is_heat_treated = True

print(type(material))
print(type(density))
print(type(mass))
print(type(is_heat_treated))
