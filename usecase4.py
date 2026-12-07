import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

conn = sqlite3.connect("database/chicago_crime.db")

df = pd.read_sql("SELECT * FROM crime", conn)

# 1. Design and Populate Summary Tables

# Yearly Crime Summary
yearly_smry = df.groupby("year").size().reset_index(name="count_crime")

yearly_smry.to_sql(
    "yearly_crime_summary",
    conn,
    if_exists="replace",
    index=False
)

# Crime Category Summary
category_smry = df["primary_type"].value_counts().reset_index()
category_smry.columns = ["primary_type", "count_crime"]

category_smry.to_sql(
    "crime_category_summary",
    conn,
    if_exists="replace",
    index=False
)

# Community Area Summary
community_smry = (
    df[df["community_area"] != -1]["community_area"]
    .value_counts()
    .reset_index()
)

community_smry.columns = ["community_area", "count_crime"]

community_smry.to_sql(
    "community_crime_summary",
    conn,
    if_exists="replace",
    index=False
)

print("\nYearly Crime Summary:")
print(yearly_smry)

print("\nCrime Category Summary:")
print(category_smry)

print("\nCommunity Crime Summary:")
print(community_smry)


# 2. SQL Queries

# Query 1: Crime Count per Year
query1 = """
SELECT year, count_crime
FROM yearly_crime_summary
ORDER BY year;
"""

print("\nCrime Count per Year:")
print(pd.read_sql_query(query1, conn))

# Query 2: Top 5 Crime Types and Percentages
query2 = """
SELECT primary_type, count_crime,
    ROUND(
        count_crime * 100.0 /
        (SELECT SUM(count_crime) FROM crime_category_summary), 2
    ) AS percentage
FROM crime_category_summary
ORDER BY count_crime DESC
LIMIT 5;
"""

print("\nTop 5 Crime Types and Their Percentages:")
print(pd.read_sql_query(query2, conn))

# Query 3: Arrest Count per Year
query3 = """
SELECT year,
    SUM(CASE WHEN arrest = 1 THEN 1 ELSE 0 END) AS arrest_count
FROM crime
GROUP BY year
ORDER BY year;
"""

print("\nArrest Count per Year:")
print(pd.read_sql_query(query3, conn))


# 3. Database Stored Views

conn.execute("""
CREATE VIEW IF NOT EXISTS vw_crime_yearly AS
SELECT year, count_crime
FROM yearly_crime_summary
ORDER BY year;
""")

conn.execute("""
CREATE VIEW IF NOT EXISTS vw_crime_by_category AS
SELECT primary_type, count_crime
FROM crime_category_summary
ORDER BY count_crime DESC;
""")

conn.commit()

#print("\nYearly Crime View:")
#print(pd.read_sql_query("SELECT * FROM vw_crime_yearly;", conn))

#print("\nCrime by Category View:")
#print(pd.read_sql_query("SELECT * FROM vw_crime_by_category;", conn))


# 4. Pandas Integration

vw_yearly = pd.read_sql(
    "SELECT * FROM vw_crime_yearly;", conn
)

vw_category = pd.read_sql(
    "SELECT * FROM vw_crime_by_category;", conn
)

print("\nYearly Crime View:")
print(vw_yearly)

print("\nCrime Category View:")
print(vw_category)


# 5. Visualization from SQL Data

# Yearly Crime Count
plt.figure(figsize=(8, 5))

sns.barplot(
    data=vw_yearly,
    x="year",
    y="count_crime"
)

plt.title("Crime Count by Year")
plt.xlabel("Year")
plt.ylabel("Number of Crimes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Top 15 Crime Categories
top_15_categories = vw_category.head(15)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=top_15_categories,
    x="count_crime",
    y="primary_type"
)

plt.title("Top 15 Crime Categories")
plt.xlabel("Number of Crimes")
plt.ylabel("Crime Category")
plt.tight_layout()
plt.show()


# Close Database Connection
conn.close()