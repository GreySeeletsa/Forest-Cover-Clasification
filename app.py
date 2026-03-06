from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)


model = joblib.load("forest_cover.pkl")

@app.route("/")
def home():
    return render_template("index.html")

# Load the trained model
model = joblib.load("forest_cover.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    # Example: expecting elevation, aspect, slope
    elevation = data.get("elevation", 0)
    aspect = data.get("aspect", 0)
    slope = data.get("slope", 0)

    # Build input vector (expand with all features as needed)
    input_data = np.array([[elevation, aspect, slope] + [0]*(model.n_features_in_-3)])
    prediction = model.predict(input_data)[0]

    return jsonify({"cover_type": int(prediction)})

if __name__ == "__main__":
    app.run(debug=True)
