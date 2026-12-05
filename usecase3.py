import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sqlalchemy import create_engine

# Connect to SQLite database
engine = create_engine('sqlite:///database/chicago_crime.db')

df = pd.read_sql('SELECT * FROM crime', engine)

# 1. Crime Intensity by Time
df['date'] = pd.to_datetime(df['date'], errors='coerce')
df['hour'] = df['date'].dt.hour

crimes_hour = df.groupby('hour').size()

print("\nCrimes by Hour:")
print(crimes_hour)

plt.figure(figsize=(10, 5))
sns.lineplot(
    x=crimes_hour.index,
    y=crimes_hour.values,
    marker='o'
)

plt.title("Crime Intensity by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Number of Crimes")
plt.xticks(range(24))
plt.grid(True)
plt.show()


# 2. Community Area Analysis Using NumPy

community_count = df[df['community_area'] != -1]['community_area'].value_counts()

print("\nCrime Count by Community Area:")
print(community_count)

mean_crimes = np.mean(community_count)
print("\nMean Crimes per Community Area:", round(mean_crimes, 2))

plt.figure(figsize=(8, 5))
sns.boxplot(x=community_count)

plt.title("Crime Counts by Community Area")
plt.xlabel("Number of Crimes")
plt.show()

# Calculate Quartiles and IQR
Q1 = np.percentile(community_count, 25)
Q3 = np.percentile(community_count, 75)
IQR = Q3 - Q1

lbound = Q1 - 1.5 * IQR
ubound = Q3 + 1.5 * IQR

print("\nQ1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Bound:", lbound)
print("Upper Bound:", ubound)

# Identify Outliers
outliers = community_count[(community_count < lbound) | (community_count > ubound)]

print("\nOutlier Community Areas:")
print(outliers)


# 3. Crime Feature Correlation
numeric_data = df[['year', 'month', 'hour', 'arrest', 'district', 'community_area', 'beat', 'ward']].copy()

numeric_data = numeric_data.apply(pd.to_numeric, errors='coerce')

# Treat unknown identifier values as missing
numeric_data[['district', 'community_area', 'beat', 'ward']] = (
    numeric_data[['district', 'community_area', 'beat', 'ward']]
    .replace(-1, np.nan)
)

corr_matrix = numeric_data.corr()

print("\nCorrelation Matrix:")
print(corr_matrix.round(2))

plt.figure(figsize=(10, 8))
sns.heatmap(
    corr_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.title("Correlation Matrix of Crime Features")
plt.show()