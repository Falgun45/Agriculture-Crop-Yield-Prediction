from flask import Flask, request, jsonify
import joblib
import numpy as np


app = Flask(__name__)


# ==============================
# LOAD MODEL AND ENCODERS
# ==============================

model = joblib.load("crop_yield_model.pkl")
crop_encoder = joblib.load("crop_encoder.pkl")
season_encoder = joblib.load("season_encoder.pkl")
state_encoder = joblib.load("state_encoder.pkl")


print("CropYield ML Model Loaded Successfully!")


# ==============================
# HELPER FUNCTION
# ==============================

def find_encoded_value(encoder, value, field_name):

    value = str(value).strip()

    # First try exact match
    classes = list(encoder.classes_)

    if value in classes:
        return encoder.transform([value])[0]

    # Try matching after removing whitespace
    for class_value in classes:

        if str(class_value).strip() == value:
            return encoder.transform([class_value])[0]

    raise ValueError(
        f"Invalid {field_name}: '{value}'"
    )


# ==============================
# HOME ROUTE
# ==============================

@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "success": True,
        "message": "CropYield ML Service is running"
    })


# ==============================
# PREDICTION API
# ==============================

@app.route("/predict", methods=["POST"])
def predict():

    try:

        data = request.get_json()

        if not data:
            return jsonify({
                "success": False,
                "message": "Request body is required"
            }), 400


        # ==============================
        # GET INPUT VALUES
        # ==============================

        crop = data.get("crop")
        crop_year = data.get("crop_year")
        season = data.get("season")
        state = data.get("state")

        area = data.get("area")
        production = data.get("production")
        annual_rainfall = data.get("annual_rainfall")
        fertilizer = data.get("fertilizer")
        pesticide = data.get("pesticide")


        # ==============================
        # VALIDATION
        # ==============================

        required_fields = {
            "crop": crop,
            "crop_year": crop_year,
            "season": season,
            "state": state,
            "area": area,
            "production": production,
            "annual_rainfall": annual_rainfall,
            "fertilizer": fertilizer,
            "pesticide": pesticide
        }


        missing_fields = [
            field
            for field, value in required_fields.items()
            if value is None or value == ""
        ]


        if missing_fields:

            return jsonify({
                "success": False,
                "message": "Missing required fields",
                "fields": missing_fields
            }), 400


        # ==============================
        # ENCODE CATEGORICAL VALUES
        # ==============================

        crop_encoded = find_encoded_value(
            crop_encoder,
            crop,
            "crop"
        )

        season_encoded = find_encoded_value(
            season_encoder,
            season,
            "season"
        )

        state_encoded = find_encoded_value(
            state_encoder,
            state,
            "state"
        )


        # ==============================
        # CREATE MODEL INPUT
        # ==============================

        features = np.array([[
            crop_encoded,
            float(crop_year),
            season_encoded,
            state_encoded,
            float(area),
            float(production),
            float(annual_rainfall),
            float(fertilizer),
            float(pesticide)
        ]])


        # ==============================
        # PREDICTION
        # ==============================

        prediction = model.predict(features)

        predicted_yield = float(prediction[0])


        # ==============================
        # RESPONSE
        # ==============================

        return jsonify({

            "success": True,

            "message": "Crop yield predicted successfully",

            "predicted_yield": round(
                predicted_yield,
                2
            )

        })


    except ValueError as error:

        return jsonify({

            "success": False,

            "message": str(error)

        }), 400


    except Exception as error:

        print("Prediction Error:", error)

        return jsonify({

            "success": False,

            "message": "Error while predicting crop yield"

        }), 500


# ==============================
# START SERVER
# ==============================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )