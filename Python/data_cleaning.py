import pandas as p
import matplotlib.pyplot as mat
import seaborn as sns
matches = p.read_csv(r"Data/Raw/matches.csv")
deliveries = p.read_csv(r"Data/Raw/deliveries.csv")
print(matches.columns)
print(deliveries.columns)
matches.rename(
    columns={"id": "match_id"},
    inplace=True
)
print(matches["team1"].unique())
print(matches["team2"].unique())
team_mapping = {
    "Delhi Daredevils": "Delhi Capitals",
    "Kings XI Punjab": "Punjab Kings"
}

matches["team1"] = matches["team1"].replace(team_mapping)
matches["team2"] = matches["team2"].replace(team_mapping)
matches["winner"] = matches["winner"].replace(team_mapping)
matches["toss_winner"] = matches["toss_winner"].replace(team_mapping)
print(matches.isnull().sum())
matches = matches.dropna(subset=["winner"])
matches["toss_win_match_win"] = (
    matches["toss_winner"] == matches["winner"]
).astype(int)

match_runs = (
    deliveries.groupby("match_id")["total_runs"]
    .sum()
    .reset_index()
)

match_runs.rename(
    columns={"total_runs":"total_match_runs"},
    inplace=True
)
matches = matches.merge(
    match_runs,
    on="match_id",
    how="left"
)

# Remove matches without a winner
matches = matches.dropna(subset=["winner"])

# Fill missing city values
matches["city"] = matches["city"].fillna("Unknown")

# Fill missing player of match

matches["win_type"] = matches["result"]
matches.to_csv(
    "Data/Processed/clean_matches.csv",
    index=False
)

deliveries.to_csv(
    "Data/Processed/clean_deliveries.csv",
    index=False
)