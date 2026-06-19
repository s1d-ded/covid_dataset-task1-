import kagglehub
import pandas as pd
import matplotlib.pyplot as plt
import os

# Download dataset from Kaggle
path = kagglehub.dataset_download("imdevskp/corona-virus-report")

print("Dataset downloaded to:", path)
print("Files in dataset folder:")
print(os.listdir(path))

# Load CSV file
df = pd.read_csv(os.path.join(path, "covid_19_clean_complete.csv"))

# Basic cleaning
df.fillna(0, inplace=True)
df['Date'] = pd.to_datetime(df['Date'])

# Group by date
daily_data = df.groupby('Date')[['Confirmed', 'Deaths', 'Recovered']].sum()

# Plot all trends in one chart
plt.figure(figsize=(12, 6))

plt.plot(daily_data.index, daily_data['Confirmed'], label='Daily Cases')
plt.plot(daily_data.index, daily_data['Deaths'], label='Deaths')
plt.plot(daily_data.index, daily_data['Recovered'], label='Recovered')

plt.title('COVID-19 Daily Cases, Deaths and Recovery Trends')
plt.xlabel('Date')
plt.ylabel('Number of Cases')
plt.legend()
plt.grid(True)

plt.tight_layout()

# Save chart as image (optional)
plt.savefig("covid_trends.png")

# Show chart
plt.show()

print("Analysis completed successfully!")