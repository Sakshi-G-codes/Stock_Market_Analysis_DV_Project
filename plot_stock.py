import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Path to your cleaned CSV
file_path = r"C:\Users\USER\Documents\cleaned_stock_data.csv"

# Read CSV, skipping the first row, and set column names
col_names = ['Date','Open','High','Low','Close','Adj_Close','Volume','Ticker']
df = pd.read_csv(file_path, skiprows=1, header=None, names=col_names)

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Drop rows with null dates (just in case)
df.dropna(subset=['Date'], inplace=True)

# Set Seaborn style
sns.set(style="darkgrid")

# Plot closing price over time with Seaborn
plt.figure(figsize=(12,6))
sns.lineplot(data=df, x='Date', y='Close', label='Close Price')
plt.title('AAPL Closing Price Over Time (Seaborn)')
plt.xlabel('Date')
plt.ylabel('Close Price')
plt.legend()
plt.show()
