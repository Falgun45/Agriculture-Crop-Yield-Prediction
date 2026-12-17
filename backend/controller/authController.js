import {
    registerService,
    loginService
} from "../service/authService.js";


// ================= REGISTER =================

const register = async (req, res) => {

    try {

        const {
            full_name,
            username,
            email,
            password
        } = req.body;


        // Basic validation
        if (
            !full_name ||
            !username ||
            !email ||
            !password
        ) {

            return res.status(400).json({
                success: false,
                message: "Please fill in all required fields."
            });

        }


        const result =
            await registerService(
                full_name,
                username,
                email,
                password
            );


        res.status(201).json({

            success: true,

            message: "Registration successful!",

            data: result

        });

    } catch (error) {

        console.error(
            "Register error:",
            error
        );

        res.status(400).json({

            success: false,

            message: error.message

        });

    }
};


// ================= LOGIN =================

const login = async (req, res) => {

    try {

        const {
            username,
            password
        } = req.body;


        if (!username || !password) {

            return res.status(400).json({

                success: false,

                message:
                    "Please enter username and password."

            });

        }


        const result =
            await loginService(
                username,
                password
            );


        res.status(200).json({

            success: true,

            message: "Login successful!",

            data: result

        });

    } catch (error) {

        console.error(
            "Login error:",
            error
        );

        res.status(401).json({

            success: false,

            message: error.message

        });

    }
};


export {
    register,
    login
};