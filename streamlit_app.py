# ---------------------------------------------------------
# Streamlit App - CORD-19 Dataset Explorer
# ---------------------------------------------------------
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("📊 CORD-19 Data Explorer")
st.write("Explore COVID-19 research publications interactively.")

# Load the dataset
@st.cache_data
def load_data():
    return pd.read_csv("metadata.csv")

df = load_data()
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
df["year"] = df["publish_time"].dt.year

# Sidebar filters
year_range = st.slider("Select year range", 2015, 2025, (2019, 2021))

# Filter data
filtered_df = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

st.subheader("Filtered Dataset Sample")
st.write(filtered_df.head())

# Publications by year
year_counts = filtered_df["year"].value_counts().sort_index()

st.subheader("Publications by Year")
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color="skyblue")
ax.set_title("Publications by Year")
st.pyplot(fig)

# Top Journals
top_journals = filtered_df["journal"].value_counts().head(10)
st.subheader("Top Journals")
fig, ax = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax, palette="viridis")
ax.set_title("Top 10 Journals")
st.pyplot(fig)

