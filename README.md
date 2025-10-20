# 🩺 AI Medical Diagnosis System

## 📖 Project Overview
This project demonstrates **Knowledge Representation & Reasoning (KRR)** using two approaches:

1. **Prolog (with PySwip)** – A logic-based expert system connected to a Python GUI.  
2. **Rule-Based System (Python only)** – A simplified diagnosis system using if–else rules.  

The system simulates a medical diagnosis assistant for common nasal-related problems:  
- **Acute Sinusitis**  
- **Chronic Sinusitis**  
- **Rhinitis**  
- **Deviated Nasal Septum**  
- **Other (fallback)**  

---

## 📂 Project Structure
```
📁 Medical-Diagnosis-System
 ┣ 📄 diagnosis.pl         # Knowledge base in Prolog
 ┣ 📄 app.py               # Python Tkinter GUI connected with Prolog
 ┣ 📄 rule_based.py        # Rule-based system (if-else) with GUI
 ┣ 📄 patient_history.csv  # Stores patient history
 ┣ 📄 requirements.txt     # Python dependencies
 ┗ 📄 README.md            # Documentation
```

---

## ⚙️ Setup Instructions

### 1. Install Python & Virtual Environment
```bash
python3 -m venv myenv
source myenv/bin/activate     # (Linux/Mac)
myenv\Scripts\activate        # (Windows)
```

### 2. Install Dependencies
```bash
pip install pyswip tk reportlab matplotlib
```

### 3. Install SWI-Prolog
- **Mac (brew):** `brew install swi-prolog`  
- **Ubuntu/Linux:** `sudo apt install swi-prolog`  
- **Windows:** [Download from official site](https://www.swi-prolog.org/Download.html)  

---

## ▶️ How to Run

### 🔹 Approach 1: Prolog + GUI
```bash
python3 app.py
```
Steps:
1. Fill in **patient details** (Name, Age, Gender).  
2. Select **symptoms** via checkboxes.  
3. System gives:
   - ✅ Diagnosis  
   - 💊 Suggested Treatment  
   - ⚠️ Risk Level  
4. History is saved in **CSV** and a **PDF Report** is generated.  
5. Analytics Tab → Shows **charts** of diagnosis distribution & risk levels.  

---

### 🔹 Approach 2: Rule-Based System
```bash
python3 rule_based.py
```
Steps:
1. Enter **patient name, age, and symptoms (comma separated)**.  
2. Diagnosis is shown based on simple **if–else rules**.  

---

## 🌟 Features
- 🎨 **GUI with Tkinter**  
- 🤖 **Prolog reasoning with PySwip**  
- 📊 **Rule-based reasoning in Python**  
- 📝 **Patient history saved in CSV**  
- 📄 **PDF export of medical reports**  
- 📈 **Analytics (charts of diagnosis & risks)**  
- ⚡ **Two reasoning approaches: Prolog & Rule-based**  

---

## 👥 Team
- **Muhammad Abbas**  
- **Saif Ur Rahman**  

📌 Domain: Medical Diagnosis System  
📌 Submitted for: *Knowledge Representation & Reasoning*  
📌 Submitted to: **Engr. Muhammad Umer Haroon**  

---