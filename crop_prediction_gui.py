import tkinter as tk
from tkinter import ttk, messagebox
import joblib

# ==========================================
# Load Model and Encoders
# ==========================================

model = joblib.load("crop_yield_model.pkl")

crop_encoder = joblib.load("crop_encoder.pkl")
season_encoder = joblib.load("season_encoder.pkl")
state_encoder = joblib.load("state_encoder.pkl")

# ==========================================
# Prediction Function
# ==========================================

def predict_yield():
    try:
        crop = crop_combo.get()
        year = int(year_entry.get())
        season = season_combo.get()
        state = state_combo.get()
        area = float(area_entry.get())
        production = float(production_entry.get())
        rainfall = float(rainfall_entry.get())
        fertilizer = float(fertilizer_entry.get())
        pesticide = float(pesticide_entry.get())

        # Encode categorical values
        crop = crop_encoder.transform([crop])[0]
        season = season_encoder.transform([season])[0]
        state = state_encoder.transform([state])[0]

        sample = [[
            crop,
            year,
            season,
            state,
            area,
            production,
            rainfall,
            fertilizer,
            pesticide
        ]]

        prediction = model.predict(sample)

        result_label.config(
            text=f"Predicted Yield : {prediction[0]:.2f} Tons/Hectare",
            fg="green"
        )

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter valid numeric values."
        )

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )

# ==========================================
# Create Window
# ==========================================

root = tk.Tk()

root.title("Crop Yield Prediction System")

root.geometry("550x700")

root.configure(bg="#E8F5E9")

# ==========================================
# Heading
# ==========================================

heading = tk.Label(
    root,
    text="🌾 Crop Yield Prediction System 🌾",
    font=("Arial",18,"bold"),
    bg="#E8F5E9",
    fg="darkgreen"
)

heading.pack(pady=20)

# ==========================================
# Crop
# ==========================================

tk.Label(root,text="Crop",bg="#E8F5E9").pack()

crop_combo = ttk.Combobox(
    root,
    values=list(crop_encoder.classes_),
    width=40,
    state="readonly"
)

crop_combo.pack(pady=5)

# ==========================================
# Crop Year
# ==========================================

tk.Label(root,text="Crop Year",bg="#E8F5E9").pack()

year_entry = tk.Entry(root,width=42)

year_entry.pack(pady=5)

# ==========================================
# Season
# ==========================================

tk.Label(root,text="Season",bg="#E8F5E9").pack()

season_combo = ttk.Combobox(
    root,
    values=list(season_encoder.classes_),
    width=40,
    state="readonly"
)

season_combo.pack(pady=5)

# ==========================================
# State
# ==========================================

tk.Label(root,text="State",bg="#E8F5E9").pack()

state_combo = ttk.Combobox(
    root,
    values=list(state_encoder.classes_),
    width=40,
    state="readonly"
)

state_combo.pack(pady=5)

# ==========================================
# Area
# ==========================================

tk.Label(root,text="Area",bg="#E8F5E9").pack()

area_entry = tk.Entry(root,width=42)

area_entry.pack(pady=5)

# ==========================================
# Production
# ==========================================

tk.Label(root,text="Production",bg="#E8F5E9").pack()

production_entry = tk.Entry(root,width=42)

production_entry.pack(pady=5)

# ==========================================
# Rainfall
# ==========================================

tk.Label(root,text="Annual Rainfall",bg="#E8F5E9").pack()

rainfall_entry = tk.Entry(root,width=42)

rainfall_entry.pack(pady=5)

# ==========================================
# Fertilizer
# ==========================================

tk.Label(root,text="Fertilizer",bg="#E8F5E9").pack()

fertilizer_entry = tk.Entry(root,width=42)

fertilizer_entry.pack(pady=5)

# ==========================================
# Pesticide
# ==========================================

tk.Label(root,text="Pesticide",bg="#E8F5E9").pack()

pesticide_entry = tk.Entry(root,width=42)

pesticide_entry.pack(pady=5)

# ==========================================
# Predict Button
# ==========================================

predict_button = tk.Button(
    root,
    text="Predict Yield",
    font=("Arial",12,"bold"),
    bg="green",
    fg="white",
    command=predict_yield
)

predict_button.pack(pady=20)

# ==========================================
# Result
# ==========================================

result_label = tk.Label(
    root,
    text="Predicted Yield :",
    font=("Arial",14,"bold"),
    bg="#E8F5E9",
    fg="blue"
)

result_label.pack(pady=15)

# ==========================================
# Run GUI
# ==========================================

root.mainloop()