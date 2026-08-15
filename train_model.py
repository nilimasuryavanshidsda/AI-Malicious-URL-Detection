import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

print("Loading dataset...")

# Load dataset
df = pd.read_csv("dataset/malicious_phish.csv")

# Testing साठी फक्त 50,000 rows
df = df.sample(n=50000, random_state=42)

print("Dataset Loaded!")

# Clean labels
df["type"] = df["type"].astype(str).str.strip().str.lower()

# Clean labels
df["type"] = df["type"].astype(str).str.strip().str.lower()

# Remove missing values
df = df.dropna()

X = df["url"]
y = df["type"]


# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training Model...")

# Pipeline
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(analyzer="char", ngram_range=(3,5))),
    ("model", LogisticRegression(max_iter=1000))
])

# Train
pipeline.fit(X_train, y_train)

print("Model Trained!")

# Prediction
prediction = pipeline.predict(X_test)

# Accuracy
print("Accuracy:", accuracy_score(y_test, prediction))
print(classification_report(y_test, prediction))

# Save Model
joblib.dump(pipeline, "model/url_model.pkl")

print("Model Saved Successfully!")