import pandas as pd

df = pd.read_csv("C:\\Users\\Eyoel\\OneDrive\\Desktop\\tick_data\\NVDA_us_stocks_1m_2025-01-01_2026-01-01.csv")

columns = df.columns
head = df.head(2)
#info = df.info() #it runs first in the terminal.
dtype = df.dtypes # in df.info
num = len(df) # in df.info
index = df.index
describe = df.describe() # in df.info

print(f" columns: {columns} \n head: {head} \n index: {index} \n info: ")
df.info()