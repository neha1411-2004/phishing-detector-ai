import tkinter as tk

common_passwords = ["123456", "password", "admin", "qwerty", "abc123"]

def check_password():
    password = entry.get()
    strength = "Weak"
    color = "red"

    if password in common_passwords:
        result_label.config(text="Very Weak (Common Password)", fg="red")
        return

    if len(password) >= 8:
        strength = "Medium"
        color = "orange"

    if (len(password) >= 10 and 
        any(c.isupper() for c in password) and 
        any(c.isdigit() for c in password) and 
        any(c in "!@#$%^&*" for c in password)):
        strength = "Strong"
        color = "green"

    result_label.config(text=f"Strength: {strength}", fg=color)

def suggest_password():
    suggestion = "Try: Neha@1234Secure"
    result_label.config(text=suggestion, fg="blue")

root = tk.Tk()
root.title("🔐 Password Security Analyzer")
root.geometry("400x300")

tk.Label(root, text="Enter Password:", font=("Arial", 12)).pack(pady=10)

entry = tk.Entry(root, show="*", width=30)
entry.pack()

tk.Button(root, text="Check Strength", command=check_password).pack(pady=10)
tk.Button(root, text="Suggest Strong Password", command=suggest_password).pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=20)

root.mainloop()