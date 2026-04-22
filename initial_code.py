
# Get 7 days of weather
import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os

# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=(7-1))

# Format dates for API
startdate = week_ago.strftime("%Y-%m-%d")
enddate = today.strftime("%Y-%m-%d")    

url = f"https://api.open-meteo.com/v1/forecast?latitude=-26.201450&longitude=28.045490&daily=temperature_2m_max,temperature_2m_min&start_date={startdate}&end_date={enddate}"

response =requests.get(url)
data = response.json()
print(data)

#------------------------------------------------------

# Load into Pandas

daily_data = data['daily']

df = pd.DataFrame({
    'date': daily_data['time'],
    'temp_max': daily_data['temperature_2m_max'],
    'temp_min': daily_data['temperature_2m_min']
})

# Convert date column to datetime
df['date'] = pd.to_datetime(df['date'])

print(df)
print(df['date'])

#------------------------------------------------------

# Extract the daily data max and min temperatures and plot them
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['temp_max'], label='Max Temp', marker='o')  # Add markers for better visibility
plt.plot(df['date'], df['temp_min'], label='Min Temp', marker='o')  # Add markers for better visibility

# Add labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Daily Max and Min Temperatures')
plt.legend()

#rotate x-axis labels for better readability
plt.xticks(rotation=45)
plt.tight_layout()  # Adjust layout to prevent clipping of labels

plt.savefig('weather_plot.png')  # Save the plot as a PNG file

plt.show()

#------------------------------------------------------

if not os.path.exists('data'):
    os.makedirs('data')
    
#save to csv file
df.to_csv('data/weather_data.csv', index=False)
print("Data saved to data/weather_data.csv")


#------------------------------------------------------

print("Hello, World!")

# Test requests api
import requests

# Download a web page
response = requests.get("https://api.github.com")
print(response.status_code)  # Should print 200
