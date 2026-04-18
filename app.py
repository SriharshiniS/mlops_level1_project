from flask import Flask, request, jsonify
import joblib
from utils.preprocess import json_to_dataframe

app = Flask(__name__)

# Load model
model = joblib.load('model/model.joblib')

@app.route('/')
def home():
    return "MLOps API Running"

# POST API
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        df = json_to_dataframe(data)

        prediction = model.predict(df)[0]

        return jsonify({
            "prediction": int(prediction)
        })

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(debug=True)