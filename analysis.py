import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# LOAD DATASET
# ==========================

df = pd.read_csv("dataset/matches.csv")

print("=" * 50)
print("IPL DATA ANALYSIS PROJECT")
print("=" * 50)

# ==========================
# DATASET OVERVIEW
# ==========================

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

# ==========================
# TEAM WINS ANALYSIS
# ==========================

print("\n" + "=" * 50)
print("TEAM WINS ANALYSIS")
print("=" * 50)

team_wins = df["winner"].value_counts()

print(team_wins)

plt.figure(figsize=(12, 6))
team_wins.head(10).plot(kind="bar")
plt.title("Top 10 IPL Teams by Wins")
plt.xlabel("Teams")
plt.ylabel("Number of Wins")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("team_wins.png")
plt.show()

# ==========================
# TOSS IMPACT ANALYSIS
# ==========================

print("\n" + "=" * 50)
print("TOSS IMPACT ANALYSIS")
print("=" * 50)

same = df[df["toss_winner"] == df["winner"]]

won_toss_and_match = len(same)
total_matches = len(df)

percentage = (won_toss_and_match / total_matches) * 100

print(f"Toss winner also won match: {percentage:.2f}%")

labels = ["Won Toss & Match", "Won Toss but Lost Match"]
values = [won_toss_and_match,
          total_matches - won_toss_and_match]

plt.figure(figsize=(8, 8))
plt.pie(values,
        labels=labels,
        autopct="%1.1f%%")
plt.title("Impact of Toss on Match Result")
plt.savefig("toss_impact.png")
plt.show()

# ==========================
# VENUE ANALYSIS
# ==========================
print("Starting Venue Analysis")
print("\n" + "=" * 50)
print("VENUE ANALYSIS")
print("=" * 50)

venues = df["venue"].value_counts()

print(venues.head(10))

plt.figure(figsize=(12, 6))
venues.head(10).plot(kind="bar")
plt.title("Top 10 IPL Venues")
plt.xlabel("Venue")
plt.ylabel("Matches Hosted")
plt.xticks(rotation=75)
plt.tight_layout()
plt.savefig("venues.png")
plt.show()

# ==========================
# CITY ANALYSIS
# ==========================
print("Starting City Analysis")
print("\n" + "=" * 50)
print("CITY ANALYSIS")
print("=" * 50)

cities = df["city"].value_counts()

print(cities.head(10))

plt.figure(figsize=(12, 6))
cities.head(10).plot(kind="bar")
plt.title("Top 10 IPL Cities")
plt.xlabel("City")
plt.ylabel("Matches Hosted")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("cities.png")
plt.show()

# ==========================
# SEASON ANALYSIS
# ==========================
print("Starting Season Analysis")
print("\n" + "=" * 50)
print("SEASON ANALYSIS")
print("=" * 50)

seasons = df["season"].value_counts().sort_index()

print(seasons)

plt.figure(figsize=(12, 6))
seasons.plot(kind="line", marker="o")
plt.title("Matches Played Per Season")
plt.xlabel("Season")
plt.ylabel("Number of Matches")
plt.grid(True)
plt.tight_layout()
plt.savefig("season_analysis.png")
plt.show()

# ==========================
# VICTORY TYPE ANALYSIS
# ==========================
print("Starting Victory Analysis")
print("\n" + "=" * 50)
print("VICTORY TYPE ANALYSIS")
print("=" * 50)

victory_type = df["result"].value_counts()

print(victory_type)

plt.figure(figsize=(8, 8))
victory_type.plot(kind="pie",
                  autopct="%1.1f%%")
plt.title("Match Result Type")
plt.ylabel("")
plt.savefig("victory_type.png")
plt.show()

# ==========================
# FINAL INSIGHTS
# ==========================

print("\n" + "=" * 50)
print("PROJECT INSIGHTS")
print("=" * 50)

print("1. Most successful IPL teams identified.")
print("2. Toss impact on match outcomes analyzed.")
print("3. Most active venues determined.")
print("4. Most active cities identified.")
print("5. Seasonal IPL trends visualized.")
print("6. Match victory patterns analyzed.")

print("\nProject Completed Successfully!")
