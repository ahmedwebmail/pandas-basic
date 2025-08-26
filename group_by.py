import pandas as pd

df = pd.read_csv("G:\My Drive\pandas-basic\dataset\weather.csv", parse_dates=["date"])
df.set_index("date", inplace=True)

df["temperature"] = df["temperature"].interpolate()
# print(df.head(20))
# temp_data = df.groupby("city")

# for city, temp in temp_data:
    # print("city", city)
    # print("data", temp)
    # print("Minimum temparature of each city", temp.temperature.min())
    # print("Maximum temparature of each city", temp.temperature.max())

"""
Suppose you have a weather dataset with a temperature column.

You want to categorize the temperatures into ranges (like 25–30°C, 31–40°C, Others).

This grouper() function allows you to create custom bins/ranges and then use .groupby() 
to split the DataFrame into those categories.
"""

def grouper(df, index, col):
    if 25 <= df[col].loc[index] <= 30:
        return '25-30'              # Group values between 25 and 30
    elif 31 <= df[col].loc[index] <= 40:
        return '31-40'              # Group values between 31 and 40
    else:
        return 'other'              # Group all other values outside these ranges

# Group the DataFrame rows based on the custom grouper function applied to the 'temperature' column
data = df.groupby(lambda index: grouper(df, index, 'temperature'))

# Iterate through each group and print the group key and its corresponding data
for key, value in data:
    print("Key", key)               # Group label (25-30, 31-40, or other)
    print("Data", value)            # Subset of DataFrame belonging to that group
