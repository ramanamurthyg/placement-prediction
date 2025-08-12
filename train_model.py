import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load and preprocess data
df = pd.read_csv("campus_data.csv")

# Specify columns
categorical_cols = ["gender", "workex"]
numeric_cols = ["ssc_p", "hsc_p", "degree_p", "mba_p"]

# Fit one-hot encoder (use sparse_output instead of deprecated sparse)
ohe = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
ohe.fit(df[categorical_cols])

# Get new column names from encoder
encoded_cols = list(ohe.get_feature_names_out(categorical_cols))

# Transform categorical data
encoded_data = ohe.transform(df[categorical_cols])

# Combine numeric + encoded features into DataFrame
X = pd.DataFrame(encoded_data, columns=encoded_cols)
for col in numeric_cols:
    X[col] = df[col]

# Target encoding
y = df["status"].map({"Placed": 1, "Not Placed": 0})

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train RandomForest
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Save both encoder and model
with open("ohe.pkl", "wb") as f:
    pickle.dump(ohe, f)
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Saved model and encoder. Features:", X.columns.tolist())
