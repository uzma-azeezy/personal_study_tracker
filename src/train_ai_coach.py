import joblib
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer

# Load dataset
df = pd.read_csv("datasets/StudentPerformanceFactors.csv")

# Features
# Features
X = df[[
    "Hours_Studied",
    "Previous_Scores",
    "Motivation_Level"
]]

# Target
y = df["Exam_Score"]

# Numerical and categorical columns
numerical_features = [
    "Hours_Studied",
    "Previous_Scores"
]

categorical_features = [
    "Motivation_Level"
]

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("num", "passthrough", numerical_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features)
    ]
)

print("Preprocessor created successfully!")
# Create ML pipeline
model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(random_state=42))
])

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


model.fit(X_train, y_train)

print("AI model trained successfully!")

sample = pd.DataFrame({
    "Hours_Studied": [25],
    "Sleep_Hours": [8],
    "Attendance": [90],
    "Previous_Scores": [80],
    "Motivation_Level": ["High"]
})

prediction = model.predict(sample)

print(f"Predicted Exam Score: {prediction[0]:.2f}")
joblib.dump(model, "models/ai_coach.joblib")
print("Model saved successfully!")