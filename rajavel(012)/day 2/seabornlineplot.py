import seaborn as sns
import matplotlib.pyplot as plt

sns.get_dataset_names()

df=sns.load_dataset("flights")
df.head()
# Bivariable(variant) charts

#linechart
sns.lineplot(x="year",y="passengers",data=df,color="blue")
plt.title("Passenger Growth Over Years")
plt.show()

#barchart
sns.barplot(x="year",y="passengers",data=df,color="blue")
plt.title("Passengers Travel in the Year")
plt.show()
# Univariable(variant) charts

#Histogram
sns.histplot(df["passengers"],kde=True)
plt.show()

#boxplot chart
sns.boxplot(y=[-13,0,1,4,8,24])
plt.show()

#countplot= to finnd the frequency of the data
sns.countplot(x=[1,2,3,3,4,4,4,4,5,6,7])
plt.xticks()
plt.title("Number of Records per month")
plt.show()
