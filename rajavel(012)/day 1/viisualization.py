import matplotlib.pyplot as plt
import pandas as pd

data=pd.read_csv("sales_data.csv")

plt.figure(figsize=(20,6))
plt.plot(data["Date"],data["Revenue"])
plt.show()
