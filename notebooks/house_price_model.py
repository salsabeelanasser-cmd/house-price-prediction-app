import pandas as pd
import numpy as np
import re
import json
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error, r2_score

# ==========================================
# 1. Load & Inspect Data
# ==========================================
print("1. Loading dataset...")
df = pd.read_csv("house_prices.csv")

print(f"Dataset Shape: {df.shape}")
print("\n--- Missing Values Ratio ---")
print(df.isna().mean().sort_values(ascending=False))

# ==========================================
# 2. Cleaning & Feature Engineering
# ==========================================
print("\n2. Cleaning & Engineering Features...")


# أ) تحويل السعر من نصوص (Lac / Cr) إلى أرقام حقيقية بالروبية
def parse_amount(x):
    if not isinstance(x, str):
        return None
    x = x.strip().lower()
    try:
        if "lac" in x:
            return float(x.replace("lac", "").strip()) * 1e5
        if "cr" in x:
            return float(x.replace("cr", "").strip()) * 1e7
        return float(x.replace(",", ""))
    except ValueError:
        return None


df["price_clean"] = df["Amount(in rupees)"].apply(parse_amount)
df = df.dropna(subset=["price_clean"])


# ب) استخراج المساحة وتحويلها لـ sqft
def parse_area(x):
    if not isinstance(x, str):
        return None
    x = x.strip().lower()
    match = re.search(r"([\d\.]+)\s*(sqft|sqm)?", x)
    if match:
        val = float(match.group(1))
        unit = match.group(2)
        if unit == "sqm":
            val = val * 10.764
        return val
    return None


df["carpet_area_sqft"] = df["Carpet Area"].apply(parse_area)


# ج) استخراج رقم الطابق Floor
def parse_floor(x):
    if not isinstance(x, str):
        return None
    x = x.strip().lower()
    if "ground" in x or "basement" in x:
        return 0
    match = re.search(r"\d+", x)
    if match:
        return int(match.group(0))
    return None


df["floor_num"] = df["Floor"].apply(parse_floor)


# د) استخراج أرقام الحمامات والبلكونات
def parse_number(x):
    if pd.isna(x):
        return None
    if isinstance(x, (int, float)):
        return float(x)
    match = re.search(r"\d+", str(x))
    if match:
        return float(match.group(0))
    return None


df["bathroom"] = df["Bathroom"].apply(parse_number)
df["balcony"] = df["Balcony"].apply(parse_number)

# هـ) تجميع المواقع (أعلى 50 موقع والباقي other)
top_50_locations = df["location"].value_counts().head(50).index.tolist()
df["location_grouped"] = df["location"].apply(lambda x: x if x in top_50_locations else "other")

# و) تصفية القيم الشاذة Outliers
df["price_per_sqft"] = df["price_clean"] / df["carpet_area_sqft"]
low_p = df["price_per_sqft"].quantile(0.01)
high_p = df["price_per_sqft"].quantile(0.99)
df = df[(df["price_per_sqft"] >= low_p) & (df["price_per_sqft"] <= high_p)]

# ==========================================
# 3. Build Scikit-Learn Pipeline
# ==========================================
print("\n3. Building Pipelines...")

numeric_features = ["carpet_area_sqft", "floor_num", "bathroom", "balcony"]
categorical_features = ["location_grouped", "Furnishing", "Transaction", "Ownership", "facing"]

preprocessor = ColumnTransformer(
    transformers=[
        ("num", Pipeline([
            ("impute", SimpleImputer(strategy="median")),
            ("scale", StandardScaler())
        ]), numeric_features),
        ("cat", Pipeline([
            ("impute", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore"))
        ]), categorical_features)
    ]
)

X = df[numeric_features + categorical_features]
y = df["price_clean"]
y_log = np.log1p(y)

X_train, X_test, y_train_log, y_test_log = train_test_split(
    X, y_log, test_size=0.2, random_state=42
)
_, _, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ==========================================
# 4. Train & Compare Models
# ==========================================
print("\n4. Training Models...")

models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42)
}

best_pipeline = None
best_score = -1

for name, reg in models.items():
    pipeline = Pipeline([
        ("prep", preprocessor),
        ("reg", reg)
    ])

    pipeline.fit(X_train, y_train_log)

    preds_log = pipeline.predict(X_test)
    preds = np.expm1(preds_log)

    mae = mean_absolute_error(y_test, preds)
    rmse = root_mean_squared_error(y_test, preds)
    r2 = r2_score(y_test, preds)

    print(f"\n--- Model: {name} ---")
    print(f"MAE:  {mae:,.2f}")
    print(f"RMSE: {rmse:,.2f}")
    print(f"R2:   {r2:.4f}")

    if r2 > best_score:
        best_score = r2
        best_pipeline = pipeline

# ==========================================
# 5. Export Model & Allowed Locations
# ==========================================
print("\n5. Exporting Model and Locations...")

joblib.dump(best_pipeline, "../backend/models/house_price.pkl")
print("Model saved to 'house_price.pkl'")

allowed_locations = sorted(df["location_grouped"].unique().tolist())
with open("locations.json", "w") as f:
    json.dump(allowed_locations, f)
print("Locations list saved to 'locations.json'")

# Sanity Check
loaded_model = joblib.load("../backend/models/house_price.pkl")
sample = X_test.iloc[[0]]
sample_pred_log = loaded_model.predict(sample)
sample_pred = np.expm1(sample_pred_log)
print(f"\nSanity Check Prediction for 1st sample: {sample_pred[0]:,.2f} Rupees")