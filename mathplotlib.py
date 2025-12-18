import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Script started")

# Example data - replace with your CSV load if needed
data = {
    'Date': pd.date_range(start='2023-01-01', periods=10, freq='D'),
    'Close': [150, 152, 153, 151, 154, 155, 157, 156, 158, 160]
}
df = pd.DataFrame(data)

sns.set(style="darkgrid")
plt.figure(figsize=(10, 5))
sns.lineplot(data=df, x='Date', y='Close', marker='o')
plt.title('Test Plot')
plt.xlabel('Date')
plt.ylabel('Close Price')

print("Plotting now...")
plt.show()
input("Press Enter to exit...")

print("Script finished")
