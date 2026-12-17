import pool from "../config/db.js";

const createUserModel = async (
    full_name,
    username,
    email,
    password
) => {

    const result = await pool.query(
        `
        INSERT INTO crop_users
        (full_name, username, email, password)
        VALUES ($1, $2, $3, $4)
        RETURNING user_id, full_name, username, email, created_at
        `,
        [
            full_name,
            username,
            email,
            password
        ]
    );

    return result.rows[0];
};

const getUserByUsernameModel = async (username) => {

    const result = await pool.query(
        `
        SELECT *
        FROM crop_users
        WHERE username = $1
        `,
        [username]
    );

    return result.rows[0];
};

const getUserByEmailModel = async (email) => {

    const result = await pool.query(
        `
        SELECT *
        FROM crop_users
        WHERE email = $1
        `,
        [email]
    );

    return result.rows[0];
};

export {
    createUserModel,
    getUserByUsernameModel,
    getUserByEmailModel
};