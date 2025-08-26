import pandas as pd

us_weather = pd.DataFrame({
    'city': ['Chicago', 'New York', 'Dakota'],
    'temp': [20, 21, 18],
    'humidity': [69, 68, 75],
})

uk_weather = pd.DataFrame({
    'city': ['London', 'Leeds', 'Brighton'],
    'temp': [20, 15, 18],
    'humidity': [70, 75, 80],
})

df = pd.concat([us_weather, uk_weather], keys=['USA', 'UK'])

temp_df = pd.DataFrame({
    'city': ['Dakota', 'Chicago', 'New York'],
    'temp': [20, 21, 18],
}, index=[1,2,0])

windspeed_df = pd.DataFrame({
    'city': ['Chicago', 'New York'],
    'windspeed': [20, 21],
}, index=[1, 0])

# print(windspeed_df)
# print(temp_df)

# df1 = pd.concat([temp_df, windspeed_df], axis=1)
# Return common data between two data frame (inner join)
# df1 = pd.merge(temp_df, windspeed_df, on='city')

# Return common data between two data frame (Left join)
df1 = pd.merge(temp_df, windspeed_df, on='city', how='left')
print(df1)