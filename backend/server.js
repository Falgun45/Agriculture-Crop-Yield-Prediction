import express from "express";
import cors from "cors";
import dotenv from "dotenv";

import authRoutes
    from "./routes/authRoutes.js";

import predictionRoutes
    from "./routes/predictionRoutes.js";


dotenv.config();


const app = express();

const PORT =
    process.env.PORT || 3000;


// Middleware

app.use(cors());

app.use(express.json());


// Routes

app.use(
    "/api/auth",
    authRoutes
);

app.use(
    "/api/predictions",
    predictionRoutes
);


// Test route

app.get("/", (req, res) => {

    res.json({

        success: true,

        message:
            "CropYield Backend is running"

    });

});


// Start server

app.listen(PORT, () => {

    console.log(
        `CropYield backend running on http://localhost:${PORT}`
    );

});