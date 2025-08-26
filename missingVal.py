import pandas as pd

df = pd.read_csv("G:\My Drive\pandas-basic\dataset\weather_data.csv", parse_dates=["day"])
df.set_index("day", inplace=True)

# df.fillna(0, inplace=True)
"""
Fill missing values (NaN) in the DataFrame:
Replace missing 'temperature' values with the column's mean
Replace missing 'windspeed' values with the column's mean
Replace missing 'event' values with the string "No event
"""
# df = df.fillna({
#     'temperature': df.temperature.mean(),
#     'windspeed': df.windspeed.mean(),
#     'event': "No event"
# })

"""
Fill missing values (NaN) in the DataFrame by forward filling — 
each missing value is replaced with the last valid value above it
"""
# df = df.fillna(method="ffill")

"""
Fill missing (NaN) values by propagating the last valid observation 
forward (only up to 1 step ahead)
"""
# df = df.fillna(method="ffill", limit=1)
"""
Fill missing values in the DataFrame by interpolating (estimating) 
values between existing data points
"""
# df = df.interpolate()

"""
Fill missing values (NaN) in the DataFrame by reverse filling — 
each missing value is replaced with the last valid value above it
"""
# df = df.fillna(method="bfill")
print(df)