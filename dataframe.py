import pandas as pd

data = pd.read_csv('dataset/weather.csv', parse_dates=['date'])
df = pd.DataFrame(data)
# df = df.fillna({
#     "temperature": df.temperature.mean(),
#     "event": "No Event",
#     "wind_speed": df.wind_speed.mean()
# })

df = df.fillna(method="ffill", limit=1)
print(df)