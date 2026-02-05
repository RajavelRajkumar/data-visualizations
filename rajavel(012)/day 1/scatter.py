import matplotlib.pyplot as plt
import pandas as pd

data=pd.read_csv("sales_data.csv")

plt.figure(figsize=(6,4))
plt.scatter(data["Revenue"],data["Profit"],color='#069069',s=100)
plt.title("Revenue vs Profit")
plt.xlabel("Revenue")
plt.ylabel("Profit")
plt.show()
