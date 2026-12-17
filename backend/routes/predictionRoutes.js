import express from "express";

import {
    createPrediction,
    getPredictionHistory
} from "../controller/predictionController.js";

import verifyToken
    from "../middleware/authMiddleware.js";


const router = express.Router();


// =====================================================
// CREATE PREDICTION
// =====================================================

router.post(
    "/predict",
    verifyToken,
    createPrediction
);


// =====================================================
// GET PREDICTION HISTORY
// =====================================================

router.get(
    "/history",
    verifyToken,
    getPredictionHistory
);


export default router;