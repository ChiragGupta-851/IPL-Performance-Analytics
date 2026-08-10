import pandas as p
import matplotlib.pyplot as mat
import seaborn as sns

matches = p.read_csv(r"Data/Raw/matches.csv")
deliveries = p.read_csv(r"Data/Raw/deliveries.csv")
#How Many Matches Per Season
season_matches = matches["season"].value_counts().sort_index()
print(season_matches)
mat.figure(figsize=(10,5))

season_matches.plot(kind="bar")

mat.title("Matches Played Each IPL Season")
mat.xlabel("Season")
mat.ylabel("Matches")
mat.show()
#Which Teams Played The Most?
teams = p.concat(
    [matches["team1"], matches["team2"]]
).value_counts()

print(teams)
#Winner Team
wins = matches["winner"].value_counts()

print(wins)
mat.figure(figsize=(10,5))

wins.plot(kind="bar")

mat.title("Most Successful IPL Teams")
mat.ylabel("Wins")

mat.show()
#Deliveries
runs = (
    deliveries.groupby("batter")["batsman_runs"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
print(runs)
#Top Wicket Takers
wickets = (
    deliveries[deliveries["player_dismissed"].notna()]
    .groupby("bowler")
    .size()
    .sort_values(ascending=False)
    .head(10)
)
print(wickets)
#Venue Analysis
venues = matches["venue"].value_counts().head(10)
print(venues)
#Toss Impact: Does winning toss increase chances of winning?
toss_win = (
    matches["toss_winner"] == matches["winner"]
)
print(toss_win.value_counts())
print(toss_win.mean()*100)
mat.savefig("Images/matches_per_season.png")