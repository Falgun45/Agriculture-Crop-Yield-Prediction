import pool from "../config/db.js";

const createPredictionModel = async (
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
) => {

    const result = await pool.query(
        `
        INSERT INTO crop_predictions
        (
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
        )
        VALUES
        ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11)
        RETURNING *
        `,
        [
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
        ]
    );

    return result.rows[0];
};


const getPredictionsByUserModel = async (user_id) => {

    const result = await pool.query(
        `
        SELECT *
        FROM crop_predictions
        WHERE user_id = $1
        ORDER BY created_at DESC
        `,
        [user_id]
    );

    return result.rows;
};


export {
    createPredictionModel,
    getPredictionsByUserModel
};