import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("steel_data_cleaned.csv")

plt.plot(df["carbon"], df["hardness"], marker="o")

plt.xlabel("Carbon Content (%)")
plt.ylabel("Hardness (HV)")
plt.title("Carbon Content vs Hardness")

plt.show()




