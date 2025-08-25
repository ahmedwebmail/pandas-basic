import pandas as pd

df_area = pd.DataFrame({
    "country": ["UK", "USA", "India"],
    "city": ["London", "New York", "Delhi"]
})

df_data = pd.DataFrame({
    "date": ["2025-08-01", "2025-08-02", "2025-08-03"],
    "temperature": [22, 30, 35],
    "event": ["sunny", "rain", "snow"]
})

with pd.ExcelWriter("G:\My Drive\pandas-basic\dataset\weather_db.xlsx") as writer:
    df_area.to_excel(writer, sheet_name="Area")
    df_data.to_excel(writer, sheet_name="Data")