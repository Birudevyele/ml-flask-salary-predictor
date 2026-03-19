"""
train_model.py
--------------
Trains a Salary Prediction ML model using Random Forest Regressor
and saves it as a .pkl file inside /model folder.

Run this ONCE before starting the Flask app:
    python train_model.py
"""

import os
import pickle
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, r2_score

# ── 1. Generate Synthetic Training Data ───────────────────────────────────────
np.random.seed(42)
n = 500

education_levels = ["Bachelor's", "Master's", "PhD"]
job_roles        = ["Data Analyst", "Software Developer", "Data Scientist",
                    "Web Developer", "ML Engineer"]

data = {
    "years_experience": np.random.randint(0, 15, n),
    "education":        np.random.choice(education_levels, n),
    "job_role":         np.random.choice(job_roles, n),
    "num_skills":       np.random.randint(3, 15, n),
    "num_projects":     np.random.randint(1, 10, n),
}

df = pd.DataFrame(data)

# Encode categorical columns
le_edu  = LabelEncoder()
le_role = LabelEncoder()

df["education_enc"] = le_edu.fit_transform(df["education"])
df["job_role_enc"]  = le_role.fit_transform(df["job_role"])

# Create target salary (₹ LPA) with realistic logic
df["salary_lpa"] = (
    3.0
    + df["years_experience"] * 0.8
    + df["education_enc"]    * 1.5
    + df["job_role_enc"]     * 0.7
    + df["num_skills"]       * 0.3
    + df["num_projects"]     * 0.2
    + np.random.normal(0, 1, n)   # noise
).clip(2.5, 40.0).round(2)

# ── 2. Train/Test Split ───────────────────────────────────────────────────────
features = ["years_experience", "education_enc", "job_role_enc",
            "num_skills", "num_projects"]

X = df[features]
y = df["salary_lpa"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ── 3. Train Model ────────────────────────────────────────────────────────────
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# ── 4. Evaluate ───────────────────────────────────────────────────────────────
y_pred = model.predict(X_test)
print(f"✅ Model Trained Successfully!")
print(f"   MAE  : ₹{mean_absolute_error(y_test, y_pred):.2f} LPA")
print(f"   R²   : {r2_score(y_test, y_pred):.4f}")

# ── 5. Save Model + Encoders ──────────────────────────────────────────────────
os.makedirs("model", exist_ok=True)

with open("model/salary_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("model/encoders.pkl", "wb") as f:
    pickle.dump({"education": le_edu, "job_role": le_role}, f)

print("💾 model/salary_model.pkl saved!")
print("💾 model/encoders.pkl saved!")