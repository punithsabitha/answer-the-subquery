import sqlite3
import pandas as pd

# connect to database
conn = sqlite3.connect('database.sqlite')
print("Database connected")

# print all tables
tables = pd.read_sql(
    "SELECT name FROM sqlite_master WHERE type='table';",
    conn
)
print("\nTables in database")
print(tables)

# print Team table
team = pd.read_sql("SELECT * FROM Team;", conn)
print("\nTeam table")
print(team.head())


# print Team_Attributes table
team_attr = pd.read_sql("SELECT * FROM Team_Attributes;", conn)
print("\nTeam_Attributes table")
print(team_attr.head())

# subquery: teams from New York
query = """
SELECT *
FROM Team_Attributes
WHERE team_api_id IN (
    SELECT team_api_id
    FROM Team
    WHERE state = 'New York'
);
"""
result = pd.read_sql(query, conn)
print("\nTeams from New York")
print(result)

conn.close()
