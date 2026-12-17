# Name: Aditi Kumari
# Roll Number: RU-25-10072
# Unit: 5
# Question Number: 5.1
# Program: End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
from pathlib import Path
base=Path(__file__).resolve().parent
products=[('Grocery','Rice',80),('Beverage','Juice',40),('Stationery','Notebook',60),('Grocery','Flour',55)]
rows=[]
for i in range(18):
    category,product,price=products[i%4]
    rows.append([1001+i,f'2026-11-{i+1:02}', ['North','South','East'][i%3],category,product,5+i%7,price])
df=pd.DataFrame(rows,columns=['Order_ID','Date','Region','Category','Product','Units_Sold','Unit_Price'])
df.loc[2,'Units_Sold']=None; df.loc[4,'Unit_Price']=None; df.loc[7,'Region']=None
df=pd.concat([df,df.iloc[[0,3]]],ignore_index=True)
df.to_csv(base/'sales_data.csv',index=False)
df=df.drop_duplicates().copy()
for c in ['Units_Sold','Unit_Price']: df[c]=df[c].fillna(df[c].median())
for c in ['Region','Category','Product']: df[c]=df[c].fillna(df[c].mode()[0])
df['Total_Sales']=df['Units_Sold'].mul(df['Unit_Price'])
print('High sales:',df.loc[df.Total_Sales>=400,['Product','Total_Sales']]); print('First five:',df.iloc[:5])
for c in ['Region','Category']: print(df.groupby(c).Total_Sales.agg(['sum','mean','count']))
print(df.describe()); df.to_csv(base/'cleaned_sales_data.csv',index=False)
