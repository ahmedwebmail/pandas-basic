import csv
import pandas as pd

data = pd.read_csv('dataset/movies.csv ')
df = pd.DataFrame(data)
lan = df['spoken_languages']

sum_of_rating = sum(df['vote_average'])
avg_of_rating = sum(df['vote_average']) / len(df['vote_average'])
min_rating    = min(df['vote_average'])
max_rating    = max(df['vote_average'])

print(f"Total rating is:   {sum_of_rating}")
print(f"Average rating is: {avg_of_rating}")
print(f"Minimum rating is: {min_rating}")
print(f"Maximum rating is: {max_rating}")

