#python librarirs --1. pandas 2. numpy 3.matplotlib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv('sales_dataset.csv')

#checking the dataset
#print(data)

#csv file to dataframe
df = pd.DataFrame(data)
#print(type(df))

#explore the dataset
#first 5 records
#print(df.head())

#last 5 records
#print(df.tail())

#dataset clear info
#print(df.info())

#total records and columns
#print('Dataset shape',df.shape)

#Dataset total columns
#print('Dataset columns',df.columns)

#All datatype in the Dataset
# print(df.dtypes)

#Statistical summary
# print(df.describe())

#to check the null values in the dataset
#print(df.isnull().sum())

#to check the duplicate values 
#print(df.duplicated().sum())

#to remove the duplicate data
#print(df.drop_duplicates())


#conver series data to numpy
sales = df['Total_Sales_INR'].to_numpy()
Quantity = df['Quantity'].to_numpy()

#Agg function using with numpy
#print("Total sales in INR:",np.sum(sales))
#print("minimum sales in INR:",np.min(sales))
#print("maximum sales in INR:",np.max(sales))
#print("Average sales in INR:",np.mean(sales))
#print("median sales in INR:",np.median(sales))

#print("Total Quantity:",np.sum(Quantity))
#print("Minimum Quantity:",np.min(Quantity))
#print("Maximum Quantity:",np.max(Quantity))
#print("Average Quantity:",np.sum(Quantity))


#total revenue for each Quantity
total_Quantity = df.groupby('Category')["Total_Sales_INR"].sum()
print(total_Quantity)

total_Quantity = total_Quantity.sort_values(ascending=False)

print(total_Quantity)
total_Quantity.plot(kind='bar',
                    color = 'orange')
plt.title("Category-wise sales")
plt.xlabel("Category")
plt.ylabel("Total_sales")
#plt.show()

region_sales = df.groupby('Region')["Total_Sales_INR"].sum()

region_sales = region_sales.sort_values(ascending=False)
#print(region_sales)

region_sales.plot(kind='bar',
                color='red')
ply.title=("Region-wise sales")   
plt.xlabel("Region")
plt.ylabel("Total_sales")
#plt.show()

product_quantity = df.groupby('product')["Quantity"].sum()


product_quantity = product_quantity.sort_values(ascending=False)
#print(product_quantity)


region_sales.plot(kind='bar',
                   color='green')
plt.title("product quantity")
plt.xlabel("Category")
plt.ylabel("Total_sales")
#plt.show()

