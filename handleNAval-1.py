from traceback import print_tb
import numpy as np
import pandas as pd
import math

df = pd.read_csv('dataset/Sample_Stock_Data.csv')
df.rename(columns={'Company_Name': 'company', 'EPS': 'eps', 'Revenue': 'revenue',
                   'Price': 'price', 'People': 'people'}, inplace=True)

# Calculate the average revenue only from rows where revenue is positive
avg_revenue = df[df["revenue"] > 0]["revenue"].mean()

# Replace all negative revenue values in the dataframe with
# the calculated average revenue
df.loc[df["revenue"] < 0, "revenue"] = avg_revenue

# Calculate the average eps only from rows where eps is positive
avg_eps = df[df["eps"] > 0]["eps"].mean()

# Replace all negative eps values in the dataframe with
# the calculated average eps
df.loc[df["eps"] < 0, "eps"] = avg_eps

# Calculate the average eps only from rows where eps is positive
if df["price"].isnull().any():
    df.loc[df["price"].isnull(), "price"] = df["price"].mean()

# Calculate price to price
df['pe'] = df['price'] / df['eps']
print(df)

df.to_csv("G:\My Drive\pandas-basic\dataset\p1.csv", index=False)