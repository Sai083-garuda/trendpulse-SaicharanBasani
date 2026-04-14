import pandas as pd
import matplotlib.pyplot as plt
import os

# 1 — Setup
df = pd.read_csv("data/trends_analysed.csv")

os.makedirs("outputs", exist_ok=True)


# 2 — Chart 1: Top 10 Stories by Score
top_10 = df.sort_values(by="score", ascending=False).head(10)

top_10["short_title"] = top_10["title"].apply(lambda x: x[:50] + "..." if len(x) > 50 else x)

plt.figure()
plt.barh(top_10["short_title"], top_10["score"])
plt.xlabel("Score")
plt.ylabel("Story_Title")
plt.title("Top_10_Stories_by_Score")
plt.gca().invert_yaxis()

plt.savefig("outputs/chart1_top_stories.png")
plt.show()

# 3 — Chart 2: Stories per Category
category_counts = df["category"].value_counts()

plt.figure()
plt.bar(category_counts.index, category_counts.values)
plt.xlabel("Category")
plt.ylabel("No_of_Stories")
plt.title("Stories_per_each_Category")

plt.savefig("outputs/chart2_categories.png")
plt.show()

# 4 — Chart 3: Score vs Comments
popular = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]

plt.figure()

plt.scatter(popular["score"], popular["num_comments"], label="Popular")
plt.scatter(not_popular["score"], not_popular["num_comments"], label="Not_Popular")

plt.xlabel("Score")
plt.ylabel("No_of_Comments")
plt.title("Score_vs_Comments")
plt.legend()

plt.savefig("outputs/chart3_scatter.png")

plt.show()


#::::::::::::::::BONUS DASHBOARD:::::::::::::::::::::::::::

# Create subplots (1 row, 3 columns)
fig, axes = plt.subplots(1, 3, figsize=(18, 5))


# Chart 1:
top10 = df.sort_values(by="score", ascending=False).head(10).copy()
top10["short_title"] = top10["title"].apply(lambda x: x[:50] + "..." if len(x) > 50 else x)

axes[0].barh(top10["short_title"], top10["score"])
axes[0].set_title("Top_10_Stories")
axes[0].set_xlabel("Score")
axes[0].invert_yaxis()


# Chart 2: 
category_counts = df["category"].value_counts()

axes[1].bar(category_counts.index, category_counts.values)
axes[1].set_title("Stories_per_Category")
axes[1].set_xlabel("Category")
axes[1].set_ylabel("Count")

# Chart 3: 

popular = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]

axes[2].scatter(popular["score"], popular["num_comments"], label="Popular")
axes[2].scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular")

axes[2].set_title("Score_vs_Comments")
axes[2].set_xlabel("Score")
axes[2].set_ylabel("Comments")
axes[2].legend()


# Overall
fig.suptitle("TrendPulse_Dashboard", fontsize=16)

plt.tight_layout()
plt.savefig("outputs/dashboard.png")

# Show dashboard
plt.show()