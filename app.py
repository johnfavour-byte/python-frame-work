# app.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("metadata.csv")
df = df[['title', 'abstract', 'publish_time', 'journal', 'authors']]
df = df.dropna(subset=['title', 'abstract', 'publish_time'])
df['year'] = pd.to_datetime(df['publish_time'], errors='coerce').dt.year

st.title("CORD-19 Research Papers Dashboard")

# Dataset Preview
st.subheader("Dataset Preview")
st.write(df.head())

# Papers per year
st.subheader("Papers Published by Year")
papers_per_year = df['year'].value_counts().sort_index()
st.bar_chart(papers_per_year)

# Top Journals
st.subheader("Top Journals by Number of Papers")
top_journals = df['journal'].value_counts().head(10)
st.bar_chart(top_journals)

# Top Authors
st.subheader("Top Authors")
df['author_list'] = df['authors'].str.split(";")
all_authors = df['author_list'].explode()
top_authors = all_authors.value_counts().head(10)

fig, ax = plt.subplots()
sns.barplot(y=top_authors.index, x=top_authors.values, ax=ax, palette="Blues_r")
ax.set_title("Top 10 Authors by Number of Papers")
st.pyplot(fig)
