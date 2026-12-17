import {
    predictionService,
    getPredictionHistoryService
} from "../service/predictionService.js";


// =====================================================
// CREATE PREDICTION
// =====================================================

const createPrediction = async (req, res) => {

    try {

        const user_id =
            req.user.user_id;

        const {
            crop,
            crop_year,
            season,
            state,
            area,
            production,
            annual_rainfall,
            fertilizer,
            pesticide
        } = req.body;


        // =========================
        // VALIDATION
        // =========================

        if (
            !crop ||
            !crop_year ||
            !season ||
            !state ||
            area === undefined ||
            production === undefined ||
            annual_rainfall === undefined ||
            fertilizer === undefined ||
            pesticide === undefined
        ) {

            return res.status(400).json({

                success: false,

                message:
                    "All prediction fields are required."

            });

        }


        // =========================
        // CALL SERVICE
        // =========================

        const result =
            await predictionService(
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
            );


        // =========================
        // RESPONSE
        // =========================

        res.status(201).json({

            success: true,

            message:
                "Crop yield predicted and saved successfully",

            data: result

        });


    } catch (error) {

        console.error(
            "Prediction error:",
            error
        );


        res.status(500).json({

            success: false,

            message:
                "Error predicting crop yield",

            error:
                error.message

        });

    }

};



// =====================================================
// GET PREDICTION HISTORY
// =====================================================

const getPredictionHistory = async (req, res) => {

    try {

        // Get logged-in user's ID
        const user_id =
            req.user.user_id;


        // Get predictions from service
        const result =
            await getPredictionHistoryService(
                user_id
            );


        // Send response
        res.status(200).json({

            success: true,

            message:
                "Prediction history fetched successfully",

            data: result

        });


    } catch (error) {

        console.error(
            "Prediction history error:",
            error
        );


        res.status(500).json({

            success: false,

            message:
                "Error fetching prediction history",

            error:
                error.message

        });

    }

};



// =====================================================
// EXPORT
// =====================================================

export {
    createPrediction,
    getPredictionHistory
};