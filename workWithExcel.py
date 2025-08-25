import pandas as pd

df_movies = pd.read_excel("dataset/movies_db.xlsx", "movies")
df_financial = pd.read_excel("dataset/movies_db.xlsx", "financials")

'''
Define a function to standardize currency values
If the value is "$$" or "Dollars", replace it with "USD"
Otherwise, keep the original value
'''
def standardize_currency(curr):
    if curr == "$$" or curr == "Dollars":
        return "USD"
    else:
        return curr

"""
Read the Excel file "movies_db.xlsx", sheet "financials"
While reading, apply the 'standardize_currency' function
to the 'currency' column (using the converters argument)
"""
df_financial = pd.read_excel("dataset/movies_db.xlsx", "financials", converters={
    'currency': standardize_currency
})

"""
Merge the two DataFrames (df_movies and df_financial) based on the common column "movie_id".
This will combine rows from both DataFrames where "movie_id" matches.
"""
df_merged = pd.merge(
    df_movies,
    df_financial,
    on="movie_id"
)

"""
Save the DataFrame 'df_merged' into an Excel file at the given path.
- "G:\My Drive\pandas-basic\dataset\movies_merge_db.xlsx" is the file location.
- sheet_name="Sheet1" stores the data in a sheet named "Sheet1".
- index=False means do not write the DataFrame index into the Excel file.
"""
df_merged.to_excel("G:\My Drive\pandas-basic\dataset\movies_merge_db.xlsx",sheet_name="Sheet1", index=False )