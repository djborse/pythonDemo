# Demo to handle the data analysis processing
import pandas as pd
import numpy as np

path ="C:/Digambar/Python/MyRepo/pythonDemo/MyAssignments/Table1.xlsx"
df = pd.read_excel(path)
print(df)
#print(df.head(2))
#headers = ["Table_2","Table_3","Table_4","Table_5","Table_6","Table_7","Table_8","Table_9"]
#df.columns = headers
#print(df)
#df = df.drop([5],axis=0)
#df = df.dropna()
df = df.replace(np.nan,88)
df["Multi_7"] = df["Multi_7"].astype(int)
print(df)
dfv2 = df
# Data normalization methods
#1. Simple Feature Scaling Method : Range 0 TO 1
# value = value / value_max
#df["Length"] = df["Length"]/df["Length"].max()
#print(df)

#2. Min-Max Method : Range 0 TO 1
#df["Length"] = (df["Length"] - df["Length"].min())/(df["Length"].max() - df["Length"].min())


# 3. Z-score Method : Range -3 TO +3
# value = (value - value_mean)/ value_std_deviation
#df["Length"] = (df["Length"] - df["Length"].mean())/(df["Length"].std())
#print(df)

# Numerical to categorical conversion of data , ie creating bins for data
bins = np.linspace(min(df["Length"]), max(df["Length"]), 4)
group_name = ["Low", "Medium", "High"]
df["Length.binned"] = pd.cut(df["Length"], bins, labels=group_name, include_lowest=True)
print(df)

# Categorical to Numeric conversion, it creates each unique value_row into different columns and then set T/F for each row
df_cat= pd.get_dummies(df["Length"])
print(df_cat)

# value count of a column : count of each value in particular column
index = pd.Index(df["Length"])
print (index.value_counts())

# Plotting graph from table
# BoxPlot
import  seaborn as sns
p1 = sns.boxplot(x="Length", y="Multi_2", data=df)
# below call is to save the graph to Image file
import matplotlib.pyplot as plt
plt.savefig("graph1_Multi_2")
# close call is to close the graph plotting transaction , next plot will be new graph
plt.close()
p2 = sns.boxplot(x="Length", y="Multi_3", data=df)
plt.savefig("graph1_Multi_3")
plt.close()
# Scatter Plot
x = df["Length"]
y = df["Multi_2"]
plt.scatter(x,y)
plt.title("Scatter plot Length vs Multi_2")
plt.xlabel("Length")
plt.ylabel("Multiplier of 2")
plt.savefig("Scattergraph1_Multi_2")
plt.close()

#print (dfv2.info(True))
# Grouping Need help for it aggregator not working , getting error
#     raise TypeError(f"{dtype} type does not support {how} operations")
# TypeError: category type does not support sum operations
#grp = dfv2.groupby("Multi_2")
#grp.aggregate("sum")
#grp.size()
#grp.mean()
#print(grp)

# Groupby function , group by on column A on column B
l = [['apple' ,1], ['apple' ,2], ['apple' ,2], ['ball',1], ['ball',1],['apple' ,3]]
df_10 = pd.DataFrame(l , columns = ["A","B"])
print(df_10)
df_10 = df_10.groupby("A")["B"].sum()
print(df_10)

# Pivot of table data
df_20 = pd.DataFrame({'S.No' : [1,2,3,4,5], 'A' : ['apple','ant','ankle','air','arm'] , 'B' : ['ball', 'bat' , 'bear' ,
'balloon','boy'], 'c': ['cat','cake' , 'car' , 'cow' , 'coat'], 'D': ['dog' , 'duck' , 'doll' , 'deer' , 'drum']})
print(df_20)
df_20_pivot = df_20.pivot(index="A", columns="B", values="c")
print(df_20_pivot)
df_20.pivot(index = 'S.No' , columns = 'A' , values = ['B','c'])

## Heat map : Plotting three columns on X-Y axis with different scale of colors
np.random.seed(0) # This will generate the same data for every run
uniform_data = np.random.rand(5,6) # this will generate5 rows and 6 columns data
print(uniform_data)
heap_map = sns.heatmap(uniform_data)
plt.savefig("Heapmap")
plt.close()
heap_map2 = sns.heatmap(uniform_data, vmin=0, vmax=1) ##This will print the range on Y axis
plt.savefig("Heapmap2")
plt.close()
normal_data = np.random.randn(6,6)
print(normal_data)
heap_map3 = sns.heatmap(normal_data, center=0) ##This will print the 0 as center of axis
plt.savefig("Heapmap3")
plt.close()

flights = sns.load_dataset("flights")
print(flights)
## "month" , "year" , "passengers")
flights = flights.pivot(index="month",columns= "year" , values="passengers")
heat_map_4 = sns.heatmap(flights)
plt.savefig("flights_Heapmap3")
plt.close()

# ANOVA : ANalysis Of VAriation
# F- test and p test
#CORRELATION
# MEASURES TO WHAT EXTENT DIFFERENT VARIABLES ARE INTERDEPENDENT. E.G: LUNG CANCER > SMOKING

# Simple and Multiple linear Regression topic to be discovered in detail

