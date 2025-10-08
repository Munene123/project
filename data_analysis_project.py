# ---------------------------------------------------------
# Data Analysis Project - CORD-19 Dataset
# Author: Maxwell
# ---------------------------------------------------------

# Part 1: Data Loading and Basic Exploration
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset (make sure metadata.csv is in the same folder)
try:
    df = pd.read_csv("metadata.csv")
    print("✅ Dataset loaded successfully!")
except FileNotFoundError:
    print("❌ metadata.csv not found. Please download it and place it in the project folder.")
    exit()

# Show first few rows
print("\n🔎 First 5 rows of the dataset:")
print(df.head())

# Dataset dimensions
print("\n📊 Dataset dimensions (rows, columns):", df.shape)

# Data types and structure
print("\nℹ️ Data info:")
print(df.info())

# Missing values check
print("\n❗ Missing values in each column:")
print(df.isnull().sum())

# Basic statistics
print("\n📈 Basic statistics of numerical columns:")
print(df.describe())

# ---------------------------------------------------------
# Part 2: Data Cleaning and Preparation
# ---------------------------------------------------------

# Convert publish_time to datetime
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")

# Extract year
df["year"] = df["publish_time"].dt.year

# Create new column: Abstract word count
df["abstract_word_count"] = df["abstract"].astype(str).apply(lambda x: len(x.split()))

# Drop rows with missing 'title' or 'publish_time'
df_clean = df.dropna(subset=["title", "publish_time"])

print("\n✅ Data cleaned. New dimensions:", df_clean.shape)

# ---------------------------------------------------------
# Part 3: Data Analysis and Visualization
# ---------------------------------------------------------

# Count papers by year
year_counts = df_clean["year"].value_counts().sort_index()
print("\n📊 Publications by year:")
print(year_counts)

# Top journals
top_journals = df_clean["journal"].value_counts().head(10)
print("\n🏆 Top journals publishing COVID-19 research:")
print(top_journals)

# ---- Visualizations ----

# 1. Publications over time
plt.figure(figsize=(10,5))
plt.bar(year_counts.index, year_counts.values, color="skyblue")
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Publications")
plt.savefig("publications_by_year.png")
plt.show()

# 2. Top journals
plt.figure(figsize=(10,5))
sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis")
plt.title("Top 10 Journals Publishing COVID-19 Research")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.savefig("top_journals.png")
plt.show()

# 3. Abstract word count distribution
plt.figure(figsize=(8,5))
sns.histplot(df_clean["abstract_word_count"], bins=50, kde=True)
plt.title("Distribution of Abstract Word Counts")
plt.xlabel("Word Count")
plt.ylabel("Frequency")
plt.savefig("abstract_word_distribution.png")
plt.show()

# 4. Scatter plot: abstract word count vs. year
plt.figure(figsize=(8,5))
plt.scatter(df_clean["year"], df_clean["abstract_word_count"], alpha=0.3)
plt.title("Abstract Word Count by Year")
plt.xlabel("Year")
plt.ylabel("Word Count")
plt.savefig("wordcount_vs_year.png")
plt.show()

print("\n✅ Analysis complete. Visualizations saved as PNG files.")
