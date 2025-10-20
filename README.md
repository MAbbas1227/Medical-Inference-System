# Medical-Inference-System
An AI-powered medical diagnosis system built with Prolog and Python. Combines logical reasoning, rule-based inference, and a smart GUI to assist in diagnosing sinus-related conditions. Developed as part of a Knowledge Representation &amp; Reasoning project — where logic meets healthcare.

#  AI Medical Diagnosis System  

This project is a **hybrid expert system** designed to diagnose common nasal-related medical problems using two different knowledge-based approaches:  
1. **Prolog + Python (PySwip)** – A logic-based expert system connected through a Python GUI.  
2. **Rule-Based System (Python only)** – A simple and fast rule engine using conditional reasoning.  

It aims to act like a smart assistant for doctors or patients by suggesting possible diagnoses, treatments, and prevention tips based on symptoms.

---

## Project Overview
This project was developed for our **Knowledge Representation & Reasoning (KRR)** course to demonstrate how AI systems can reason using facts and rules.  
The system identifies diseases such as:

- Acute Sinusitis  
- Chronic Sinusitis  
- Rhinitis  
- Deviated Nasal Septum  
- Other (general conditions)

Both approaches include a **Tkinter GUI**, allowing users to easily enter patient details, select symptoms, and get instant diagnosis results.

---

##  Folder Structure
┣ 📄 diagnosis.pl # Prolog knowledge base (facts and rules)
┣ 📄 app.py # Python GUI connected with Prolog
┣ 📄 rule_based.py # Python-only rule-based system
┣ 📄 patient_history.csv # Stores patient history automatically
┣ 📄 requirements.txt # Dependencies
┣ 📄 README.md # Project documentation





---

## Features
- Logic-based reasoning using **Prolog**
- Rule-based reasoning using **Python**
- Simple and clean **Tkinter GUI**
- Auto-generated **PDF diagnosis reports**
- Patient history stored in CSV format
- Severity detection (mild, moderate, severe)
- Risk level classification (low, medium, high)
- Treatment and prevention recommendations

---

##  How It Works
1. The user enters the **patient details** (name, age, gender).  
2. Selects or enters **symptoms** from the interface.  
3. The system uses **Prolog rules** to infer the most likely diagnosis.  
4. It also provides **severity**, **risk level**, **treatment**, and **prevention** details.  
5. Finally, the report is saved automatically as a **PDF**.

---

##  How to Run

### Step 1 – Clone the Repository
```bash
git clone https://github.com/<your-username>/ai-medical-diagnosis-system.git
cd ai-medical-diagnosis-system




**Step 2 – Create and Activate a Virtual Environment**
python3 -m venv myenv
source myenv/bin/activate   # macOS/Linux
myenv\Scripts\activate      # Windows
**
Step 3 – Install Dependencies
pip install -r requirements.txt

Step 4 – Run the Prolog Version
python3 app.py

Step 5 – Run the Rule-Based Version
python3 rule_based.py**



