import tkinter as tk
from tkinter import messagebox
def calculate_interest():
    try:
        principal = float(entry_principal.get())
        time = float(entry_time.get())
        rate = float(entry_rate.get())
        simple_interest = (principal * time * rate) / 100
        compound_interest = principal * ((1 + rate / 100) ** time) - principal
        label_si_result.config(text=f"Simple Interest: {simple_interest:.2f}")
        label_ci_result.config(text=f"Compound Interest: {compound_interest:.2f}")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values.")
root = tk.Tk()
root.title("Simple & Compound Interest Calculator")
root.geometry("360x300")
label_principal = tk.Label(root, text="Principal Amount:")
label_principal.pack()
entry_principal = tk.Entry(root)
entry_principal.pack()
label_time = tk.Label(root, text="Time Period (years):")
label_time.pack()
entry_time = tk.Entry(root)
entry_time.pack()
label_rate = tk.Label(root, text="Rate of Interest (%):")
label_rate.pack()
entry_rate = tk.Entry(root)
entry_rate.pack()
btn_calculate = tk.Button(root, text="Calculate", command=calculate_interest)
btn_calculate.pack(pady=10)
label_si_result = tk.Label(root, text="Simple Interest: ")
label_si_result.pack()
label_ci_result = tk.Label(root, text="Compound Interest: ")
label_ci_result.pack()
root.mainloop()