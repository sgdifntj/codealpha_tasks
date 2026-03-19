import pandas as pd

# 1. CSV file ko load karein
df = pd.read_csv("books_data.csv")

print("--- RAW DATA (Pehle 5 rows) ---")
print(df.head())
print("\n--- DATA INFO (Data Types Check) ---")
print(df.info())  # Yeh batayega ki Price aur Rating 'object' (text) hain ya number

# --- DATA CLEANING SHURU ---

# 2. Price column ko clean karna
# Problem: Price abhi text hai (e.g., "£51.77"). Humein '£' hatana hai aur number banana hai.
# Agar aapke data me 'Â£' jaisa kuch ajeeb symbol aa raha hai, to hum direct regex use karenge.
df['Price'] = df['Price'].str.replace('£', '', regex=False)  # Currency symbol hataya
df['Price'] = df['Price'].str.replace('Â', '', regex=False)  # Agar koi encoding error character hai to hataya
df['Price'] = pd.to_numeric(df['Price'])  # Ab text ko number (float) banaya

# 3. Rating column ko clean karna
# Problem: Rating abhi words me hai ('One', 'Two'). Humein number chahiye.
rating_map = {
    'One': 1,
    'Two': 2,
    'Three': 3,
    'Four': 4,
    'Five': 5
}
# Map function use karke words ko numbers se replace karein
df['Rating'] = df['Rating'].map(rating_map)

# 4. Check karein koi data missing toh nahi?
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Agar rating me koi missing value ho (NaN), toh use 0 se bhar dein (Optional)
df['Rating'] = df['Rating'].fillna(0)

# --- ANALYSIS (Jawab dhundhna) ---

print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())  # Yeh batayega: Avg Price, Min Price, Max Price kya hai

# Sawal 1: Average Price kya hai?
avg_price = df['Price'].mean()
print(f"\nAverage Book Price: £{avg_price:.2f}")

# Sawal 1: Sabse sasta book kaunsi hai?
min_price_book = df.loc[df['Price'].idxmin()]
print(f"Cheapest Book: {min_price_book['Book Title']} (£{min_price_book['Price']})")

# Sawal 2: Sabse mehngi book kaunsi hai?
max_price_book = df.loc[df['Price'].idxmax()]
print(f"\nMost Expensive Book: {max_price_book['Book Title']} (£{max_price_book['Price']})")


# Sawal 3: Ratings ka distribution kya hai? (Kitni books ko 5 star mile?)
print("\n--- RATING COUNT ---")
print(df['Rating'].value_counts())

# 5. Cleaned Data ko nayi CSV me save karein (Task 3 ke liye)
df.to_csv("books_cleaned.csv", index=False)
print("\nSuccess! Cleaned data saved to 'books_cleaned.csv'")