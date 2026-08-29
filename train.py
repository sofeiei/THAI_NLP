import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from data import get_mock_data
# from preprocess import preprocess_text
from api.preprocess import preprocess_text


print("Loading…")
df = get_mock_data()
df['cleaned_text'] = df['text'].apply(preprocess_text)

X_train, X_test, y_train, y_test = train_test_split(
    df['cleaned_text'], df['label'], test_size=0.2, random_state=42
)

vectorizer = TfidfVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)

model = MultinomialNB()
model.fit(X_train_vec, y_train)

# บันทึกไฟล์ลงในโฟลเดอร์ api/ โดยตรง
API_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'api')
os.makedirs(API_DIR, exist_ok=True)

joblib.dump(model, os.path.join(API_DIR, 'model.pkl'))
joblib.dump(vectorizer, os.path.join(API_DIR, 'vectorizer.pkl'))

print("Complete! Saved to api/model.pkl and api/vectorizer.pkl")
