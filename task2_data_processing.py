import pandas as pd
import os

data_dir = 'data'
files=[f for f in os.listdir(data_dir) if f.endswith('.json')]

trending_file=max(files)
file_path=os.path.join(data_dir,trending_file)
df=pd.read_json(file_path)

print(f"Loaded{len(df)} records from {trending_file}")

#Task 2: Data Cleaning 
df=df.drop_duplicates(subset="post_id")
df=df.dropna(subset=["post_id","title","score"])
df["score"]=df["score"].astype(int)
df["num_comments"]=df["num_comments"].astype(int)
df=df[df["score"]>=5]
df["title"]=df["title"].str.strip()
print(f"After cleaning, {len(df)} records remain.")

## Task-3 save clean the data into a CSV file
outcome_file="data/trends_clean.csv"
df.to_csv(outcome_file,index=False)
print(f"Cleaned data saved to {outcome_file}")

category_counts=df["category"].value_counts()
print("\nStories per category:")
print(category_counts)
