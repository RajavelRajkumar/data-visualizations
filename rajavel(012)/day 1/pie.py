import matplotlib.pyplot as plt
import pandas as pd

data=pd.read_csv("sales_data.csv")
product_revenue = data.groupby('Product')['Revenue'].sum()
plt.figure(figsize=(6,6))
plt.pie(product_revenue, labels=product_revenue.index, autopct="%1%%")
plt.title("Revenue Shared by Product")

plt.show()
