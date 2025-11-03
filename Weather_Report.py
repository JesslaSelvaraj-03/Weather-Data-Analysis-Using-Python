import pandas as pd

df = pd.read_csv('weather_stats.csv')
print("First 5 rows:\n", df.head())


if df.isnull().values.any():
    print("\nNull values found:")
    print(df.isnull().sum())

    
    df = df.fillna(df.mean(numeric_only=True))
    print("\nMissing values filled with column mean.")
    
    df.to_csv('cleaned_weather_Stats.csv', index=False)
    print("\n Cleaned dataset saved as 'cleaned_weather_Stats.csv'")
else:
    print("\nNo null values found in the dataset.")


if 'weather' in df.columns:
    df['weather'] = df['weather'].str.capitalize()
    print("\nWeather condition counts:")
    print(df['weather'].value_counts())
else:
    print("\n'weather' column not found in the dataset.")

Rainy_days = df[df['WeatherCondition'] == 'rain']
print(Rainy_days.head())


df = df[df['Temperature'] <= 40]
print(df.head())


df['WindSpeed'] = df['Wind_Speed'] + 5
print(df['WindSpeed'].head())

mean_temp_per_season = df.groupby('Season')['Temperature'].mean()
print(mean_temp_per_season)

import matplotlib.pyplot as plt

df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

plt.figure(figsize=(10,5))
plt.plot(df['Date'], df['Temperature'], label='Temperature', color='red')
plt.plot(df['Date'], df['Humidity'], label='Humidity', color='blue')
plt.xlabel('Date')
plt.ylabel('Values')
plt.title('Temperature and Humidity Trends Over Time')
plt.legend()
plt.show(block=False)
plt.pause(3)
print("Graph Showed")

df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

filtered_data = df[(df['Date'] >= '2021-01-01') & (df['Date'] <= '2021-06-30')]
print(filtered_data)
