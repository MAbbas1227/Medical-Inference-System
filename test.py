import tkinter as tk
from pyswip import Prolog

# Initialize Prolog
prolog = Prolog()
# Add some facts
prolog.assertz("father(michael,john)")
prolog.assertz("father(michael,mary)")
prolog.assertz("father(george,alice)")

# Create main window
root = tk.Tk()
root.title("Prolog Query GUI")

# Function to run query and display results
def run_query():
    query = query_entry.get()
    try:
        results = list(prolog.query(query))
        if results:
            output_label.config(text=f"Results:\n{results}")
        else:
            output_label.config(text="No results found.")
    except Exception as e:
        output_label.config(text=f"Error: {e}")

# GUI widgets
tk.Label(root, text="Enter Prolog query (use variables, e.g., father(michael, X))").pack(pady=5)
query_entry = tk.Entry(root, width=50)
query_entry.pack(pady=5)

run_button = tk.Button(root, text="Run Query", command=run_query)
run_button.pack(pady=10)

output_label = tk.Label(root, text="", justify="left")
output_label.pack(pady=10)

# Run the GUI
root.mainloop()
