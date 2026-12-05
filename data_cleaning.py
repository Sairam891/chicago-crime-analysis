import pandas as pd
import numpy as np
from sqlalchemy import create_engine


df = pd.read_csv('data/chicago_crime_dataset.csv')

print("Original Dataset Shape:", df.shape)

# Select 100,000 random records
df = df.sample(n=100000, random_state=42).copy()

print("\nFirst 10 Rows:\n", df.head(10))

print("\nDataset Information:")
df.info()

rows, columns = df.shape

print("\nNo. of rows:", rows)
print("No. of columns:", columns)


# 2. Clean the dataset

# Standardize column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# Convert date into datetime format
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Remove unnecessary columns
df.drop(["updated_on", "year", "location"], axis=1, inplace=True)

# Important fields
key_fields = [
    "case_number",
    "date",
    "primary_type",
    "description",
    "iucr",
    "district",
    "ward",
    "community_area",
    "beat",
    "location_description"
]

print("\nMissing Values in Key Fields:")
print(df[key_fields].isnull().sum())

# Remove records with missing essential fields
df.dropna(
    subset=["case_number", "date", "primary_type"],
    inplace=True
)

# Fill missing categorical values
categorical_fields = [
    "description",
    "iucr",
    "fbi_code",
    "location_description"
]

for column in categorical_fields:
    df[column] = df[column].fillna("Unknown")

# Fill missing identifier values
identifier_fields = [
    "district",
    "ward",
    "community_area",
    "beat"
]

for column in identifier_fields:
    df[column] = df[column].fillna(-1)

print("\nFirst 10 Cleaned Rows:")
print(df.head(10))

print("\nKey Fields Data Types:")
print(df[key_fields].dtypes)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


# 3. Generate New Features

df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day_of_week"] = df["date"].dt.day_name()

print("\nGenerated New Features:")
print(df[["date", "year", "month", "day_of_week"]].head(10))


# 4. Use NumPy for Missing Value Analysis

# Calculate missing percentage
mis_percentage = (df.isnull().sum() / len(df)) * 100

print("\nMissing Percentage:")
print(mis_percentage.round(2))

# Use NumPy to identify columns with more than 50% missing values
columns_to_drop = df.columns[
    np.where(mis_percentage > 50)[0]
]

print("\nColumns with More Than 50% Missing Values:")
print(columns_to_drop.tolist())

# Drop columns with more than 50% missing values
df.drop(columns=columns_to_drop, inplace=True)

print("\nDataset Shape After Removing Columns:")
print(df.shape)


# 5. Insert Cleaned Data into Database

engine = create_engine("sqlite:///database/chicago_crime.db")

df.to_sql("crime", engine, if_exists="replace", index=False)

print("\nCrime table successfully created!")


# 6. Basic Dataset Statistics

crime_types = df["primary_type"].nunique()
print("\nNumber of Unique Crimes:", crime_types)

print("\nEarliest Date:", df["date"].min())
print("Latest Date:", df["date"].max())

print("\nMissing Dates:", df["date"].isnull().sum())

print("\nRecords by Year:")
print(df["year"].value_counts().sort_index())