from tkinter import *
from tkinter import messagebox, ttk
from pyswip import Prolog
import csv, os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

# Initialize Prolog
prolog = Prolog()
prolog.consult("diagnosis.pl")

# ---------------- PDF Export ----------------
def export_pdf(patient, age, gender, symptoms, diagnosis, treatment, notes, risk):
    filename = f"{patient}_report.pdf"
    c = canvas.Canvas(filename, pagesize=letter)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(200, 750, "AI Medical Diagnosis Report")
    c.setFont("Helvetica", 12)
    c.drawString(50, 720, f"Patient: {patient}")
    c.drawString(50, 700, f"Age: {age} | Gender: {gender}")
    c.drawString(50, 680, f"Symptoms: {symptoms}")
    c.drawString(50, 660, f"Diagnosis: {diagnosis}")
    c.drawString(50, 640, f"Treatment: {treatment}")
    c.drawString(50, 620, f"Risk Level: {risk}")
    c.drawString(50, 600, f"Doctor Notes: {notes}")
    c.save()
    messagebox.showinfo("Exported", f"Report saved as {filename}")

# ---------------- Main GUI ----------------
root = Tk()
root.title("AI Medical Diagnosis System")
root.geometry("900x700")
root.configure(bg="#ecf0f1")

notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both")

# ---------------- TAB 1: Diagnosis ----------------
frame_diagnosis = Frame(notebook, bg="#ecf0f1")
notebook.add(frame_diagnosis, text="Diagnosis")

Label(frame_diagnosis, text="🤖 AI Medical Diagnosis System",
      font=("Helvetica", 20, "bold"), bg="#ecf0f1", fg="#2c3e50").pack(pady=15)

# Patient info
info_frame = Frame(frame_diagnosis, bg="#ecf0f1")
info_frame.pack(pady=10)

Label(info_frame, text="Name:", bg="#ecf0f1").grid(row=0, column=0, padx=5, pady=5, sticky=W)
entry_name = Entry(info_frame, width=20)
entry_name.grid(row=0, column=1, padx=5, pady=5)

Label(info_frame, text="Age:", bg="#ecf0f1").grid(row=0, column=2, padx=5, pady=5, sticky=W)
entry_age = Entry(info_frame, width=10)
entry_age.grid(row=0, column=3, padx=5, pady=5)

Label(info_frame, text="Gender:", bg="#ecf0f1").grid(row=0, column=4, padx=5, pady=5, sticky=W)
gender_combo = ttk.Combobox(info_frame, values=["Male", "Female", "Other"], width=10)
gender_combo.grid(row=0, column=5, padx=5, pady=5)

# Symptoms
symptom_frame = LabelFrame(frame_diagnosis, text="Select Symptoms", padx=10, pady=10, bg="#ecf0f1")
symptom_frame.pack(pady=10, fill="both")

symptom_vars = {}
symptoms = ["nasal_congestion", "facial_pain", "loss_of_smell", "nasal_blockage",
            "fever", "headache", "nasal_discharge", "facial_pressure",
            "sore_throat", "cough", "mucus_in_throat", "bad_breath",
            "sneezing", "runny_nose", "itchy_eyes", "watery_eyes",
            "breathing_difficulty", "snoring"]

for i, sym in enumerate(symptoms):
    var = IntVar()
    chk = Checkbutton(symptom_frame, text=sym.replace("_", " ").title(),
                      variable=var, bg="#ecf0f1")
    chk.grid(row=i//3, column=i%3, sticky=W, padx=10, pady=5)
    symptom_vars[sym] = var

# ---------------- Diagnosis Function ----------------
def diagnose():
    patient = entry_name.get().strip().replace(" ", "_").lower()
    age = entry_age.get().strip()
    gender = gender_combo.get()

    if not patient or not age or not gender:
        messagebox.showerror("Input Error", "Please fill all patient details")
        return

    # clear previous facts
    list(prolog.query("retractall(has(_, _))"))

    selected = []
    for s, var in symptom_vars.items():
        if var.get():
            selected.append(s)
            prolog.assertz(f"has({patient}, {s})")

    if not selected:
        messagebox.showerror("Input Error", "Please select at least one symptom")
        return

    # ---------------- Diagnosis with severity ----------------
    result = list(prolog.query(f"diagnose({patient}, Disease, Severity)"))

    if result:
        diagnosis = result[0]['Disease']
        severity = result[0]['Severity']
    else:
        diagnosis = "other"
        severity = "none"

    # ---------------- Treatment ----------------
    treatment_result = list(prolog.query(f"treatment({diagnosis}, {severity}, T)"))
    if treatment_result:
        treatment = treatment_result[0]['T']
    else:
        treatment = "Consult a doctor."

    # ---------------- Prevention ----------------
    prevention_result = list(prolog.query(f"prevention({diagnosis}, P)"))
    prevention = prevention_result[0]['P'] if prevention_result else "General health precautions."

    # ---------------- Risk Level ----------------
    if severity in ["severe", "very_severe"]:
        risk = "High"
        risk_label.config(text=f"Risk Level: {risk}", fg="red")
    elif severity == "moderate":
        risk = "Medium"
        risk_label.config(text=f"Risk Level: {risk}", fg="orange")
    elif severity == "mild":
        risk = "Low"
        risk_label.config(text=f"Risk Level: {risk}", fg="green")
    else:
        risk = "Unknown"
        risk_label.config(text=f"Risk Level: {risk}", fg="grey")

    # ---------------- Display Results ----------------
    result_box.delete(1.0, END)
    result_box.insert(END, f"👤 Patient: {patient.replace('_',' ').title()}\n")
    result_box.insert(END, f"📅 Age: {age} | Gender: {gender}\n")
    result_box.insert(END, f"⚠️ Symptoms: {', '.join(selected)}\n\n")
    result_box.insert(END, f"✅ Diagnosis: {diagnosis.replace('_',' ').title()}\n")
    result_box.insert(END, f"📊 Severity: {severity.title()}\n")
    result_box.insert(END, f"💊 Treatment: {treatment}\n")
    result_box.insert(END, f"🛡 Prevention: {prevention}\n")

    notes = doctor_notes.get("1.0", END).strip()

    # ---------------- Save History ----------------
    with open("patient_history.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([patient, age, gender, ",".join(selected),
                         diagnosis, severity, treatment, prevention, notes, risk])

    # ---------------- Export PDF ----------------
    export_pdf(patient, age, gender, ",".join(selected),
               f"{diagnosis} ({severity})", treatment, notes, risk)

# ---------------- Diagnose Button ----------------
Button(frame_diagnosis, text="🔍 Diagnose", command=diagnose,
       font=("Arial", 14, "bold"), bg="#27ae60", fg="white", padx=10, pady=5).pack(pady=15)

# Result + Notes
result_box = Text(frame_diagnosis, height=8, width=90, wrap=WORD, font=("Arial", 12))
result_box.pack(pady=10)

Label(frame_diagnosis, text="Doctor Notes:", bg="#ecf0f1").pack()
doctor_notes = Text(frame_diagnosis, height=4, width=80)
doctor_notes.pack(pady=5)

risk_label = Label(frame_diagnosis, text="Risk Level: -", font=("Helvetica", 14, "bold"), bg="#ecf0f1")
risk_label.pack(pady=5)

# ---------------- TAB 2: History ----------------
frame_history = Frame(notebook, bg="#ecf0f1")
notebook.add(frame_history, text="History")

Label(frame_history, text="📜 Patient Diagnosis History",
      font=("Helvetica", 18, "bold"), bg="#ecf0f1").pack(pady=10)

search_var = StringVar()
search_entry = Entry(frame_history, textvariable=search_var, width=30)
search_entry.pack(pady=5)
search_var.set("")

cols = ("Name", "Age", "Gender", "Symptoms", "Diagnosis", "Severity", "Treatment", "Prevention", "Notes", "Risk")
tree = ttk.Treeview(frame_history, columns=cols, show="headings", height=15)
for col in cols:
    tree.heading(col, text=col)
    tree.column(col, width=120)
tree.pack(expand=True, fill="both", padx=10, pady=10)

def load_history():
    tree.delete(*tree.get_children())
    if os.path.exists("patient_history.csv"):
        with open("patient_history.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if search_var.get().lower() in ",".join(row).lower():
                    while len(row) < 10:
                        row.append("Unknown")
                    tree.insert("", END, values=row)

Button(frame_history, text="🔄 Refresh History", command=load_history,
       font=("Arial", 12, "bold"), bg="#2980b9", fg="white").pack(pady=10)

# ---------------- Run App ----------------
root.mainloop()
