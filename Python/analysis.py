import pandas as p
import matplotlib.pyplot as mat
import seaborn as sns
matches = p.read_csv(r"Data/Raw/matches.csv")
deliveries = p.read_csv(r"Data/Raw/deliveries.csv")
matches.rename(
    columns={"id": "match_id"},
    inplace=True
)
team_wins = (
    matches["winner"]
    .value_counts()
)

print(team_wins)
team_matches = p.concat(
    [
        matches["team1"],
        matches["team2"]
    ]
).value_counts()

team_win_percentage = (
    team_wins / team_matches * 100
).sort_values(ascending=False)

print(team_win_percentage)
season_matches = (
    matches["season"]
    .value_counts()
    .sort_index()
)

print(season_matches)
deliveries_with_season = deliveries.merge(
    matches[["match_id", "season"]],
    on="match_id",
    how="left"
)

season_runs = (
    deliveries_with_season.groupby("season")["total_runs"]
    .sum()
)

print(season_runs)
top_batsmen = (
    deliveries.groupby("batter")["batsman_runs"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_batsmen)
top_bowlers = (
    deliveries[deliveries["player_dismissed"].notna()]
    .groupby("bowler")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

print(top_bowlers)
toss_analysis = matches["toss_win_match_win"] = (
    matches["toss_winner"] == matches["winner"]
)

toss_analysis = (
    matches["toss_win_match_win"]
    .value_counts()
)

print(toss_analysis)

print(
    "Toss win success percentage:",
    matches["toss_win_match_win"].mean() * 100
)


venues = (
    matches["venue"]
    .value_counts()
    .head(10)
)

print("Top 10 IPL Venues:")
print(venues)
team_wins.to_csv(
    "Data/Processed/team_wins.csv",
    header=["wins"]
)
team_win_percentage.to_csv(
    "Data/Processed/team_win_percentage.csv",
    header=["win_percentage"]
)

season_matches.to_csv(
    "Data/Processed/season_matches.csv",
    header=["matches"]
)

season_runs.to_csv(
    "Data/Processed/season_runs.csv",
    header=["runs"]
)

top_batsmen.to_csv(
    "Data/Processed/top_batsmen.csv",
    header=["runs"]
)

top_bowlers.to_csv(
    "Data/Processed/top_bowlers.csv",
    header=["wickets"]
)

venues.to_csv(
    "Data/Processed/top_venues.csv",
    header=["matches"]
)
