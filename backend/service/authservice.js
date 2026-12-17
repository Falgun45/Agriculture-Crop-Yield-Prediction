import bcrypt from "bcrypt";
import jwt from "jsonwebtoken";

import {
    createUserModel,
    getUserByUsernameModel,
    getUserByEmailModel
} from "../model/authModel.js";


// ================= REGISTER =================

const registerService = async (
    full_name,
    username,
    email,
    password
) => {

    // Check username
    const existingUsername =
        await getUserByUsernameModel(username);

    if (existingUsername) {
        throw new Error(
            "Username already exists. Please choose another username."
        );
    }


    // Check email
    const existingEmail =
        await getUserByEmailModel(email);

    if (existingEmail) {
        throw new Error(
            "Email is already registered. Please use another email."
        );
    }


    // Hash password
    const hashedPassword =
        await bcrypt.hash(password, 10);


    // Create user
    const user = await createUserModel(
        full_name,
        username,
        email,
        hashedPassword
    );


    return user;
};


// ================= LOGIN =================

const loginService = async (
    username,
    password
) => {

    // Find user
    const user =
        await getUserByUsernameModel(username);


    if (!user) {
        throw new Error(
            "Invalid username or password."
        );
    }


    // Compare password
    const passwordMatch =
        await bcrypt.compare(
            password,
            user.password
        );


    if (!passwordMatch) {
        throw new Error(
            "Invalid username or password."
        );
    }


    // Create JWT
    const token = jwt.sign(
        {
            user_id: user.user_id,
            username: user.username
        },

        process.env.JWT_SECRET,

        {
            expiresIn: "1h"
        }
    );


    return {

        token,

        user: {
            user_id: user.user_id,
            full_name: user.full_name,
            username: user.username,
            email: user.email
        }

    };
};


// ================= EXPORT =================

export {
    registerService,
    loginService
};