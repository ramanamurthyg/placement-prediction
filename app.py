import os
import pickle
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Define absolute paths for the pickle files
base_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(base_dir, "model.pkl")
ohe_path = os.path.join(base_dir, "ohe.pkl")

# Load the trained model and encoder
with open(model_path, "rb") as f:
    model = pickle.load(f)

with open(ohe_path, "rb") as f:
    ohe = pickle.load(f)

# Define the feature columns based on the encoder
feature_cols = list(ohe.get_feature_names_out(["gender", "workex"])) + ["ssc_p", "hsc_p", "degree_p", "mba_p"]

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Retrieve form data
        gender = request.form["gender"]
        workex = request.form["workex"]
        ssc_p = float(request.form["ssc_p"])
        hsc_p = float(request.form["hsc_p"])
        degree_p = float(request.form["degree_p"])
        mba_p = float(request.form["mba_p"])
    except Exception as e:
        return render_template("index.html", prediction_text=f"Invalid input: {e}")

    # Prepare input data for prediction
    input_cat = pd.DataFrame([[gender, workex]], columns=["gender", "workex"])
    encoded_input = ohe.transform(input_cat)
    input_df = pd.DataFrame(encoded_input, columns=ohe.get_feature_names_out())
    input_df["ssc_p"] = ssc_p
    input_df["hsc_p"] = hsc_p
    input_df["degree_p"] = degree_p
    input_df["mba_p"] = mba_p

    # Ensure the input data has the same columns as the model expects
    input_df = input_df[feature_cols]

    # Make prediction
    pred = model.predict(input_df)[0]
    result = "Placed" if pred == 1 else "Not Placed"

    return render_template("result.html", prediction=result)

@app.route('/test-debugger')
def test_debugger():
    raise Exception("This is a test exception to trigger the debugger.")

if __name__ == "__main__":
    app.run(debug=True)
