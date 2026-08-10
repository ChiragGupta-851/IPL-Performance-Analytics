import pandas as p
import sqlite3

# Read CSV data
df = p.read_csv(r"Data/Processed/clean_matches.csv")

# Convert date to proper date format
df['date'] = p.to_datetime(df['date'], errors='coerce').dt.date

# Connect to SQLite database (or create if it doesn't exist)
conn = sqlite3.connect('matches.db')
cursor = conn.cursor()

# Create table
cursor.execute('''
CREATE TABLE IF NOT EXISTS matches (
    match_id TEXT PRIMARY KEY,
    season TEXT,
    city TEXT,
    date DATE,
    match_type TEXT,
    player_of_match TEXT,
    venue TEXT,
    team1 TEXT,
    team2 TEXT,
    toss_winner TEXT,
    toss_decision TEXT,
    winner TEXT,
    result TEXT,
    result_margin REAL,
    target_runs INTEGER,
    target_overs INTEGER,
    super_over BOOLEAN,
    method TEXT,
    umpire1 TEXT,
    umpire2 TEXT,
    toss_win_match_win BOOLEAN,
    total_match_runs INTEGER,
    win_type TEXT
)
''')

# Prepare insert statement
insert_sql = '''
INSERT OR REPLACE INTO matches (
    match_id, season, city, date, match_type, player_of_match, venue,
    team1, team2, toss_winner, toss_decision, winner, result, result_margin,
    target_runs, target_overs, super_over, method, umpire1, umpire2,
    toss_win_match_win, total_match_runs, win_type
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
'''
print(df.columns.tolist())
# Insert data
for index, row in df.iterrows():
    try:
        print(f"Processing row {index}")

        data = (
            row['match_id'],
            row['season'],
            row['city'],
            row['date'],
            row['match_type'],
            row['player_of_match'],
            row['venue'],
            row['team1'],
            row['team2'],
            row['toss_winner'],
            row['toss_decision'],
            row['winner'],
            row['result'],
            row['result_margin'],
            row['target_runs'],
            row['target_overs'],
            row['super_over'],
            row['method'],
            row['umpire1'],
            row['umpire2'],
            row['toss_win_match_win'],
            row['total_match_runs'],
            row['win_type']
        )

        cursor.execute(insert_sql, data)

    except Exception as e:
        print(f"\nError on row {index}")
        print(e)
        print(row)
        break
q1 = """SELECT COUNT(*) AS total_matches FROM matches;
      """
cursor.execute(q1)
q2 = """SELECT season, COUNT(*) AS matches_in_season
FROM matches
GROUP BY season
ORDER BY season;
"""
cursor.execute(q2)

q3 = """SELECT player_of_match, COUNT(*) AS awards
FROM matches
GROUP BY player_of_match
ORDER BY awards DESC
LIMIT 10;"""
cursor.execute(q3)
q4 = """SELECT AVG(result_margin) AS avg_margin
FROM matches
WHERE result_margin IS NOT NULL;"""
cursor.execute(q4)

q5 = """
SELECT winner, COUNT(*) AS wins
FROM matches
GROUP BY winner
ORDER BY wins DESC
LIMIT 10;
"""

cursor.execute(q5)
results = cursor.fetchall()

for row in results:
    print(row)


# Commit and close
conn.commit()
conn.close()
print("Data loaded into matches.db successfully.")