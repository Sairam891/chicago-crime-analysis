from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)


# Connect to SQLite Database
def get_connection():
    conn = sqlite3.connect("database/chicago_crime.db")
    conn.row_factory = sqlite3.Row
    return conn


# Main Dashboard Route
@app.route("/")
def dashboard():

    conn = get_connection()

    # Use Case 2: Crime Trend Over Years
    uc2_year = conn.execute("""
        SELECT year, COUNT(*) AS count_crime
        FROM crime
        GROUP BY year
        ORDER BY year
    """).fetchall()

    # Use Case 2: Top 10 Crime Categories
    uc2_category = conn.execute("""
        SELECT primary_type, COUNT(*) AS count_crime
        FROM crime
        GROUP BY primary_type
        ORDER BY count_crime DESC
        LIMIT 10
    """).fetchall()


    # Use Case 3: Crime Intensity by Hour
    uc3_hour = conn.execute("""
        SELECT
            CAST(strftime('%H', date) AS INTEGER) AS hour,
            COUNT(*) AS count_crime
        FROM crime
        GROUP BY hour
        ORDER BY hour
    """).fetchall()

    # Use Case 3: Top 10 Community Areas
    uc3_community = conn.execute("""
        SELECT community_area, COUNT(*) AS count_crime
        FROM crime
        WHERE community_area != -1
        GROUP BY community_area
        ORDER BY count_crime DESC
        LIMIT 10
    """).fetchall()


    # Use Case 4: Yearly Crime Summary
    uc4_year = conn.execute("""
        SELECT year, count_crime
        FROM yearly_crime_summary
        ORDER BY year
    """).fetchall()

    # Use Case 4: Crime Category Summary
    uc4_category = conn.execute("""
        SELECT primary_type, count_crime
        FROM vw_crime_by_category
        ORDER BY count_crime DESC
        LIMIT 15
    """).fetchall()


    # Convert Database Rows into Dictionaries
    uc2_year = [dict(row) for row in uc2_year]
    uc2_category = [dict(row) for row in uc2_category]

    uc3_hour = [dict(row) for row in uc3_hour]
    uc3_community = [dict(row) for row in uc3_community]

    uc4_year = [dict(row) for row in uc4_year]
    uc4_category = [dict(row) for row in uc4_category]

    conn.close()

    # Send Data to Frontend
    return render_template(
        "index.html",

        uc2_year=uc2_year,
        uc2_category=uc2_category,

        uc3_hour=uc3_hour,
        uc3_community=uc3_community,

        uc4_year=uc4_year,
        uc4_category=uc4_category
    )


# API Route to Get Crime Records
@app.route("/api/crimes", methods=["GET"])
def get_crimes():

    conn = get_connection()

    records = conn.execute("""
        SELECT id, case_number, date, primary_type,
               description, location_description,
               arrest, domestic, district, community_area
        FROM crime
        ORDER BY id DESC
        LIMIT 20
    """).fetchall()

    conn.close()

    return jsonify([dict(row) for row in records])


if __name__ == "__main__":
    app.run(debug=True)
