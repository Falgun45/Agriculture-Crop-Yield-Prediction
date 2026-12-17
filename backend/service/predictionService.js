import {
    createPredictionModel,
    getPredictionsByUserModel
} from "../model/predictionModel.js";


// =====================================================
// CREATE PREDICTION
// =====================================================

const predictionService = async (
    user_id,
    crop,
    crop_year,
    season,
    state,
    area,
    production,
    annual_rainfall,
    fertilizer,
    pesticide
) => {

    // =========================
    // SEND DATA TO PYTHON ML API
    // =========================

    const response = await fetch(
        "http://127.0.0.1:5000/predict",
        {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                crop,
                crop_year,
                season,
                state,
                area,
                production,
                annual_rainfall,
                fertilizer,
                pesticide
            })
        }
    );


    if (!response.ok) {

        throw new Error(
            "Prediction service failed"
        );

    }


    const predictionResult =
        await response.json();


    if (!predictionResult.success) {

        throw new Error(
            predictionResult.message ||
            "Crop prediction failed"
        );

    }


    const predicted_yield =
        predictionResult.predicted_yield;


    // =========================
    // SAVE PREDICTION
    // =========================

    const savedPrediction =
        await createPredictionModel(
            user_id,
            crop,
            crop_year,
            season,
            state,
            area,
            production,
            annual_rainfall,
            fertilizer,
            pesticide,
            predicted_yield
        );


    return savedPrediction;
};



// =====================================================
// GET USER PREDICTION HISTORY
// =====================================================

const getPredictionHistoryService = async (
    user_id
) => {

    const predictions =
        await getPredictionsByUserModel(
            user_id
        );

    return predictions;
};



export {
    predictionService,
    getPredictionHistoryService
};