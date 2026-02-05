import matplotlib.pyplot as plt
import pandas as pd

data=pd.read_csv("sales_data.csv")

plt.figure(figsize=(10,6))
plt.bar(data["Product"],data["Units Sold"],color='#0')
plt.title(" BAR CHARTS")
plt.xlabel("Product")
plt.ylabel("Units Sold")
plt.show()
