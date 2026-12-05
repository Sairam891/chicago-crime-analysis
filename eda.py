import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

# Connect to SQLite database
engine = create_engine('sqlite:///database/chicago_crime.db')

# Read cleaned data from database
df = pd.read_sql('SELECT * FROM crime', engine)

#print(df.head())

# 1. Crime Trend Over Years

crime_year = df.groupby('year').size()

plt.figure(figsize=(8, 5))
sns.lineplot(x=crime_year.index, y=crime_year.values, marker="o")

plt.title("Total Number of Crimes per Year")
plt.xlabel("Year")
plt.ylabel("Number of Crimes")
plt.grid(True)
plt.show()


# 2. Crime Distribution by Category

count_crime = df['primary_type'].value_counts()

crime_per = (count_crime / len(df)) * 100

crime_dist = pd.DataFrame({
    "Count": count_crime,
    "Percentage": crime_per
})

print("\nCrime Distribution by Category:")
print(crime_dist.round(2))

# Top 10 Crime Categories

top_ten = count_crime.head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_ten.values, y=top_ten.index)

plt.title("Top 10 Crime Categories")
plt.xlabel("Number of Crimes")
plt.ylabel("Category")
plt.show()


# 3. Arrests and Crime Outcomes

arrest_rate = df['arrest'].mean() * 100

print("\nOverall Arrest Rate:", round(arrest_rate, 2), "%")


# 4. Heatmap of Crime by Month and Day of Week

crime_hp = pd.crosstab(df['month'], df['day_of_week'])

order = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday"
]

crime_hp = crime_hp.reindex(columns=order, fill_value=0)

plt.figure(figsize=(10, 6))
sns.heatmap(crime_hp, annot=True, fmt="d", cmap="YlOrRd")

plt.title("Crime Frequency by Month and Day of Week")
plt.xlabel("Day of Week")
plt.ylabel("Month")
plt.show()


# 5. Top Community Areas

community_counts = df[
    df['community_area'] != -1
]['community_area'].value_counts()

top_10_communities = community_counts.head(10)

print("\nTop 10 Community Areas:")
print(top_10_communities)

plt.figure(figsize=(10, 6))
sns.barplot(
    x=top_10_communities.values,
    y=top_10_communities.index
)

plt.title("Top 10 Community Areas by Crime Count")
plt.xlabel("Number of Crimes")
plt.ylabel("Community Area")
plt.show()


# 6. Arrest Rate by Year

arrest_rate_yr = df.groupby('year')['arrest'].mean() * 100

print("\nArrest Rate by Year:")
print(arrest_rate_yr.round(2))