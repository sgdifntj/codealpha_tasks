import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Clean ki hui CSV file ko load karein
df = pd.read_csv("books_cleaned.csv")

# Graphs ki styling set karein (taaki professional lage)
sns.set_theme(style="whitegrid")

print("Generating Charts...")

# ==========================================
# Chart 1: Bar Chart (Ratings ka count)
# ==========================================
plt.figure(figsize=(8, 5))
# Countplot ginta hai ki kitni books ko 1 star mila, kitni ko 2 star, etc.
sns.countplot(x='Rating', data=df, palette='viridis')
plt.title('Number of Books per Rating', fontsize=14, fontweight='bold')
plt.xlabel('Rating (1 to 5 Stars)', fontsize=12)
plt.ylabel('Number of Books', fontsize=12)

# Image ko save karein (GitHub par upload karne ke kaam aayega)
plt.savefig('chart1_rating_count.png', bbox_inches='tight')
plt.show() # Chart ko screen par dikhayega

# ==========================================
# Chart 2: Histogram (Price ka distribution)
# ==========================================
plt.figure(figsize=(8, 5))
# Histplot batata hai ki zyada tar books kis price range me hain
sns.histplot(df['Price'], bins=15, kde=True, color='skyblue')
plt.title('Distribution of Book Prices', fontsize=14, fontweight='bold')
plt.xlabel('Price (£)', fontsize=12)
plt.ylabel('Frequency (Number of Books)', fontsize=12)

plt.savefig('chart2_price_distribution.png', bbox_inches='tight')
plt.show()

# ==========================================
# Chart 3: Box Plot (Price vs Rating)
# ==========================================
plt.figure(figsize=(8, 5))
# Boxplot dikhata hai ki kya 5-star rating wali books zyada mehngi hoti hain?
sns.boxplot(x='Rating', y='Price', data=df, palette='coolwarm')
plt.title('Book Price vs Rating', fontsize=14, fontweight='bold')
plt.xlabel('Rating (Stars)', fontsize=12)
plt.ylabel('Price (£)', fontsize=12)

plt.savefig('chart3_price_vs_rating.png', bbox_inches='tight')
plt.show()

print("All charts generated and saved successfully!")