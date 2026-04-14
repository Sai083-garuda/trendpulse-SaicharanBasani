#Task -1 
import pandas as pd
import numpy as np  

df = pd.read_csv("data/trends_clean.csv")#loading the CSV file into the dataframe using pandas

print("First 5 rows:") ## Printing the first 5 rows of the dataframe 
print(df.head())

print("\nShape_of_DataFrame (rows, columns):")
print(df.shape)

avg_score = df["score"].mean() #calculating the average score of the posts
avg_comments = df["num_comments"].mean()

print("\nAverage_Score:", avg_score)#printing the average score of the posts
print("Average_No_of_Comments:", avg_comments)


#Task 2:
#by using the pandas and Numpy libraries we can calculate 
# the mean median and standard deviation /low and high scores 
#categories most stories 
#most_popular_story
df = pd.read_csv("data/trends_clean.csv")

scores = df["score"].to_numpy()
comments = df["num_comments"].to_numpy()

print("Score_Statistics:")
print("Mean:", np.mean(scores))
print("Median:", np.median(scores))
print("Standard_Deviation:", np.std(scores))

print("\nScore Range:")
print("Highest_Score:", np.max(scores))
print("Lowest_Score:", np.min(scores))


categories = df["category"].to_numpy()
unique, counts = np.unique(categories, return_counts=True)
max_index = np.argmax(counts)

print("\nCategory with Most Stories:")
print("Category:", unique[max_index])
print("Count:", counts[max_index])

max_comments = np.argmax(comments)
most_popular_story = df.iloc[max_comments]

print("\nStory with Most Comments:")
print("Title:", most_popular_story["title"])
print("No._of_Comments:", most_popular_story["num_comments"])

#Task-3:

df["engagement"] = df["num_comments"] / (df["score"] + 1)

avg_score = df["score"].mean()

df["is_popular"] = df["score"] > avg_score

print(df[["title", "score", "num_comments", "engagement", "is_popular"]].head())

#task 4:

df["engagement"] = df["num_comments"] / (df["score"] + 1)
avg_score = df["score"].mean()
df["is_popular"] = df["score"] > avg_score

output_path = "data/trends_analysed.csv"
df.to_csv(output_path, index=False)

print(f" Data successfully saved to {output_path}")