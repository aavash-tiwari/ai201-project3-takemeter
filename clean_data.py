import pandas as pd

# Load your raw dataset
df = pd.read_csv('cleaned_dataset.csv') # change to your actual filename

# Drop exact duplicate posts
df = df.drop_duplicates(subset=['text'])

# Save it back out
df.to_csv('cleaned_dataset.csv', index=False)
print(f"Dataset cleaned. Remaining unique rows: {len(df)}")