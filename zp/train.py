import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
from utils import normalize_amharic

# 1. DATA LOADING & FALLBACK
FILE_NAME = 'amharic_news.csv'

if not os.path.exists(FILE_NAME):
    print(f"--- Warning: '{FILE_NAME}' not found. Creating a sample dataset for you. ---")
    # This ensures the code runs immediately for testing
    data = {
        'text': [
            'ጠቅላይ ሚኒስትሩ ከአውሮፓ መሪዎች ጋር ተወያዩ', 'በአዲስ አበባ የሰላም ኮንፈረንስ ተካሄደ',
            'አርሰናል የሊጉን መሪነት ተረከበ', 'ኢትዮጵያ በረጅም ርቀት ሩጫ አሸነፈች',
            'የንግድ ባንክ አዲስ የቁጠባ ወለድ ይፋ አደረገ', 'የአለም የነዳጅ ዋጋ በከፍተኛ ሁኔታ ጨመረ',
            'የምርጫ ቦርድ አዲስ መመሪያ አወጣ', 'ደቡብ አፍሪካ በክሪኬት ጨዋታ አሸነፈች',
            'የኢትዮጵያ አየር መንገድ አዳዲስ አውሮፕላኖችን ገዛ'
        ],
        'category': ['Politics', 'Politics', 'Sports', 'Sports', 'Business', 'Business', 'Politics', 'Sports', 'Business']
    }
    df = pd.DataFrame(data)
    df.to_csv(FILE_NAME, index=False, encoding='utf-8-sig')
else:
    # Load your actual data with UTF-8 encoding for Amharic support
    df = pd.read_csv(FILE_NAME, encoding='utf-8-sig')

print(f"Successfully loaded {len(df)} rows of data.")

# 2. PREPROCESSING
print("Cleaning Amharic text...")
df['text'] = df['text'].apply(normalize_amharic)

# 3. SPLIT DATA (80% Train, 20% Test)
X_train, X_test, y_train, y_test = train_test_split(
    df['text'], df['category'], test_size=0.2, random_state=42
)

# 4. FEATURE EXTRACTION (TF-IDF)
# Converts Amharic words into numbers the AI can understand
vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# 5. MODELING
# Baseline: Logistic Regression
print("Training Baseline: Logistic Regression...")
baseline_model = LogisticRegression(max_iter=1000)
baseline_model.fit(X_train_tfidf, y_train)

# Advanced: Random Forest
print("Training Advanced: Random Forest...")
advanced_model = RandomForestClassifier(n_estimators=100, random_state=42)
advanced_model.fit(X_train_tfidf, y_train)

# 6. EVALUATION (For your Report)
def evaluate(model, name):
    preds = model.predict(X_test_tfidf)
    print(f"\n--- {name} Results ---")
    print(f"Accuracy: {accuracy_score(y_test, preds):.2%}")
    print(classification_report(y_test, preds))

evaluate(baseline_model, "BASELINE (Logistic Regression)")
evaluate(advanced_model, "ADVANCED (Random Forest)")

# 7. EXPORT FOR DEPLOYMENT
# We save the Advanced model as it usually handles Amharic nuances better
joblib.dump(advanced_model, 'amharic_news_model.pkl')
joblib.dump(vectorizer, 'tfidf_vectorizer.pkl')

print("\nSuccess! 'amharic_news_model.pkl' and 'tfidf_vectorizer.pkl' are ready.")
print("Now you can run: streamlit run app.py")