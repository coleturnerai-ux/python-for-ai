import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os
# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime('%Y-%m-%d')
end_date = today.strftime('%Y-%m-%d')
# Get Paris Elevation for past week
url = f"https://api.open-meteo.com/v1/forecast?latitude=43.61&longitude=116.39&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

response = requests.get(url)
data = response.json()
print(data)

#------------------------------

#extract the daily data
daily_data = data['daily']
df = pd.DataFrame({
    'date': daily_data['time'],
    'max_temp': daily_data['temperature_2m_max'],
    'min_temp': daily_data['temperature_2m_min'],
})

# convert date strings to datetime
df['date'] = pd.to_datetime(df['date'])
print(df)

#----------------------------------------------------
# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['max_temp'], marker='o', label='Max Temp')
plt.plot(df['date'], df['min_temp'], marker='o', label = 'Max Temp')

# Add labels and Title
plt.xlabel('Date')
plt.ylabel('Temperature')
plt.title('Meridian Weather - Past 7 Days')
plt.legend()

# Rotate x-axis labels for readibility
plt.xticks(rotation=45)
plt.tight_layout()

#Save the plot
plt.savefig('weather_chart.png')
plt.show()

# Create data folder if it doesnt exist
if not os.path.exists('data'):
    os.makedirs('data')

# Save to CSV
df.to_csv('data/Meridian_weather.csv', index=False)
print("Data saved to data/Meridian_weather.csv")