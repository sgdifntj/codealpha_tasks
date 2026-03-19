import pandas as pd
from textblob import TextBlob
import matplotlib.pyplot as plt
import seaborn as sns
import random

# 1. Pichli cleaned file load karein
df = pd.read_csv("books_cleaned.csv")

# --- STEP A: SAMPLE DATA GENERATION ---
# Chunki website par text reviews nahi the, hum practice ke liye khud generate karenge.
# Real world me yeh step nahi hota, wahan already text column hota hai.

def generate_fake_review(rating):
    # Agar rating achi hai to positive review, kharab hai to negative
    if rating >= 4:
        reviews = ["This book is amazing!", "Loved reading it.", "Highly recommended!", "A masterpiece."]
    elif rating == 3:
        reviews = ["It was okay.", "Average read.", "Not bad, but not great.", "One time read."]
    else:
        reviews = ["Terrible book.", "Waste of money.", "Boring and slow.", "Did not like it at all."]
    return random.choice(reviews)

# Naya column 'Review_Text' banaya
df['Review_Text'] = df['Rating'].apply(generate_fake_review)

print("--- SAMPLE REVIEWS GENERATED ---")
print(df[['Book Title', 'Rating', 'Review_Text']].head())

# --- STEP B: SENTIMENT ANALYSIS (Main Task) ---

def get_sentiment_score(text):
    # TextBlob text ko padhta hai aur -1 (Negative) se +1 (Positive) ke beech number deta hai
    blob = TextBlob(text)
    return blob.sentiment.polarity

def get_sentiment_label(score):
    if score > 0:
        return 'Positive'
    elif score < 0:
        return 'Negative'
    else:
        return 'Neutral'

# Har review par function apply karein
df['Sentiment_Score'] = df['Review_Text'].apply(get_sentiment_score)
df['Sentiment_Label'] = df['Sentiment_Score'].apply(get_sentiment_label)

print("\n--- ANALYSIS COMPLETE ---")
print(df[['Review_Text', 'Sentiment_Label']].head())

# --- STEP C: VISUALIZATION ---
# Result ka Pie Chart banayenge
plt.figure(figsize=(6, 6))
sentiment_counts = df['Sentiment_Label'].value_counts()
plt.pie(sentiment_counts, labels=sentiment_counts.index, autopct='%1.1f%%', colors=['#66b3ff','#ff9999','#99ff99'])
plt.title('Sentiment Analysis Results')
plt.savefig('chart4_sentiment_pie.png')
plt.show()

# Final Data Save karein
df.to_csv("books_final_sentiment.csv", index=False)
print("\nFinal file 'books_final_sentiment.csv' saved successfully!")