import tkinter as tk
from tkinter import messagebox

# -------- Rule-Based Knowledge Base --------
def diagnose(symptoms):
    # Acute Sinusitis
    if {"fever", "headache", "nasal_discharge"}.issubset(symptoms):
        return "Acute Sinusitis", "Take rest, fluids, paracetamol, and see a doctor if persists.", "High"

    # Chronic Sinusitis
    elif {"nasal_congestion", "facial_pain", "loss_of_smell"}.issubset(symptoms):
        return "Chronic Sinusitis", "Nasal sprays, steam inhalation, possible ENT consult.", "Medium"

    # Rhinitis (allergy-related)
    elif {"sneezing", "runny_nose", "itchy_eyes"}.issubset(symptoms):
        return "Rhinitis", "Avoid allergens, antihistamines may help.", "Low"

    # Deviated Nasal Septum
    elif {"breathing_difficulty", "nasal_blockage", "snoring"}.issubset(symptoms):
        return "Deviated Nasal Septum", "Consult ENT, surgery may be needed.", "Medium"

    # If only 1–2 mild symptoms → suggest other
    elif len(symptoms) <= 2:
        return "Unclear / Common Cold", "Rest, warm fluids, observe for 2–3 days.", "Low"

    else:
        return "Other (Consult a doctor)", "Further checkup is required.", "High"


# -------- GUI --------
def run_diagnosis():
    name = entry_name.get().strip()
    age = entry_age.get().strip()
    user_input = entry_symptoms.get().strip()

    if not name or not age or not user_input:
        messagebox.showwarning("Input Error", "Please enter all details")
        return

    # convert symptoms string to list
    symptoms = [s.strip().lower().replace(" ", "_") for s in user_input.split(",")]

    diagnosis, treatment, risk = diagnose(set(symptoms))

    text_result.delete("1.0", tk.END)
    text_result.insert(tk.END, f"👤 Patient: {name}, Age: {age}\n")
    text_result.insert(tk.END, f"⚠️ Symptoms: {', '.join(symptoms)}\n\n")
    text_result.insert(tk.END, f"✅ Diagnosis: {diagnosis}\n")
    text_result.insert(tk.END, f"💊 Treatment: {treatment}\n")
    text_result.insert(tk.END, f"🔥 Risk Level: {risk}\n")


# -------- Main Window --------
root = tk.Tk()
root.title("Rule-Based Diagnosis System")
root.geometry("550x450")
root.config(bg="#f0f8ff")

# Title
tk.Label(root, text="Medical Diagnosis (Rule-Based System)", 
         font=("Arial", 16, "bold"), bg="#4682b4", fg="white", pady=10).pack(fill=tk.X)

# Patient info
frame = tk.Frame(root, bg="#f0f8ff")
frame.pack(pady=10)

tk.Label(frame, text="Name:", font=("Arial", 12), bg="#f0f8ff").grid(row=0, column=0, sticky="w")
entry_name = tk.Entry(frame, font=("Arial", 12))
entry_name.grid(row=0, column=1, padx=5)

tk.Label(frame, text="Age:", font=("Arial", 12), bg="#f0f8ff").grid(row=1, column=0, sticky="w")
entry_age = tk.Entry(frame, font=("Arial", 12))
entry_age.grid(row=1, column=1, padx=5)

# Symptoms input
tk.Label(root, text="Enter Symptoms (comma separated):", font=("Arial", 12), bg="#f0f8ff").pack()
entry_symptoms = tk.Entry(root, font=("Arial", 12), width=50)
entry_symptoms.pack(pady=5)

# Button
tk.Button(root, text="🔍 Diagnose", command=run_diagnosis, 
          font=("Arial", 12, "bold"), bg="#4682b4", fg="white").pack(pady=10)

# Result box
text_result = tk.Text(root, height=10, width=60, font=("Arial", 12))
text_result.pack(pady=10)

root.mainloop()
