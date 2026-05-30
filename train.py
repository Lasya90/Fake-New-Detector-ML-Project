import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score

# ---------------------------------------------------
# Load WELFake Dataset
# ---------------------------------------------------

df = pd.read_csv("data/WELFake_Dataset.csv")

# Keep required columns

df = df[["text", "label"]]

# Remove null values

df.dropna(inplace=True)

# Convert labels

df["label"] = df["label"].replace({
    0: "REAL",
    1: "FAKE"
})

# Shuffle dataset

df = df.sample(frac=1, random_state=42)

# ---------------------------------------------------
# Features & Labels
# ---------------------------------------------------

X = df["text"]

y = df["label"]

# ---------------------------------------------------
# Train Test Split
# ---------------------------------------------------

x_train, x_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
)

# ---------------------------------------------------
# Better TF-IDF
# ---------------------------------------------------

vectorizer = TfidfVectorizer(
    stop_words="english",
    lowercase=True,
    max_df=0.7,
    min_df=3,
    ngram_range=(1,2)
)

x_train_vectorized = vectorizer.fit_transform(x_train)

x_test_vectorized = vectorizer.transform(x_test)

# ---------------------------------------------------
# Better Model
# ---------------------------------------------------

model = PassiveAggressiveClassifier(
    max_iter=1000
)

# ---------------------------------------------------
# Train Model
# ---------------------------------------------------

model.fit(
    x_train_vectorized,
    y_train
)

# ---------------------------------------------------
# Prediction
# ---------------------------------------------------

y_pred = model.predict(x_test_vectorized)

# ---------------------------------------------------
# Accuracy
# ---------------------------------------------------

score = accuracy_score(y_test, y_pred)

print("Accuracy:", round(score * 100, 2), "%")

# ---------------------------------------------------
# Save Model
# ---------------------------------------------------

joblib.dump(model, "model.pkl")

joblib.dump(vectorizer, "vectorizer.pkl")

print("✅ Model Saved Successfully")




