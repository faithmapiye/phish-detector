import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

from features import extract_features

# --- Change these to match YOUR csv ---
CSV_PATH = "data/phishing_site_urls.csv"
URL_COLUMN = "URL"
LABEL_COLUMN = "Label"
# --------------------------------------

df = pd.read_csv(CSV_PATH)
df = df.sample(n=min(20000, len(df)), random_state=42)  # small sample = fast first run

# Turn every URL into a row of numbers
X = pd.DataFrame([extract_features(u) for u in df[URL_COLUMN]]).astype(int)
y = df[LABEL_COLUMN]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print(classification_report(y_test, model.predict(X_test)))

# Which features did the model find most useful?
importance = pd.Series(model.feature_importances_, index=X.columns)
print(importance.sort_values(ascending=False))