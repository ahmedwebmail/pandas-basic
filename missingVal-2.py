from os import times_result

import pandas as pd
import numpy as np

# df = pd.read_csv("G:\My Drive\pandas-basic\dataset\weather_data1.csv", parse_dates=["day"])
# df.set_index("day", inplace=True)

# df = df.replace(to_replace = [-99999, -88888], value = np.nan)

# df = df.replace({
#     'temperature': -99999,
#     'windspeed': [-99999, -88888],
#     'event': 'no event'
# }, np.nan)

# Create a sample DataFrame with student names, scores, and performance levels
data = {
    "student_name": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "Grace", "Hannah"],
    "level": ["Poor", "Good", "Average", "Excellent", "Exceptional", "Good", "Average", "Excellent"]
}

df = pd.DataFrame(data, columns=["student_name", "level"])

df = df.replace(["Poor", "Good", "Average", "Excellent", "Exceptional", "Good", "Average", "Excellent"],
                [1,2,3,4,5,6,7,8])
print(df)