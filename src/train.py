from sklearn.datasets import load_iris

iris = load_iris(as_frame=True)

X = iris.data

y = iris.target

print(X.head())

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("Training rows:", len(X_train))
print("Testing rows:", len(X_test))

from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

model = Pipeline(
    steps=[
        ("scaller", StandardScaler()),
        ("classifier", RandomForestClassifier(n_estimators=100, random_state=42)),
    ]
)

model.fit(X_train, y_train)
print("Training finished!")

from pathlib import Path
import joblib
from sklearn.metrics import accuracy_score

predictions = model.predict(X_test)

score = accuracy_score(y_test, predictions)
print("Test Accuracy:", score)

Path("models").mkdir(parents=True, exist_ok=True)

joblib.dump(
    {"pipeline": model, "target_names":iris.target_names},
    "models/iris_pipeline.joblib",
)

print("Model saved successfully")
