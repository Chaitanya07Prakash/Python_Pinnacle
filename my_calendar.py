import tkinter as tk
from tkinter import ttk, simpledialog, messagebox
import calendar
from datetime import datetime

# In-memory dictionary to store reminders
reminders = {}

# ---------------- Core Functions ---------------- #
def show_calendar():
    try:
        month = int(month_var.get())
        year = int(year_var.get())
        cal_text = calendar.month(year, month)
        cal_output.delete("1.0", tk.END)
        cal_output.insert(tk.END, cal_text)
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid month and year.")

def set_reminder():
    try:
        day = simpledialog.askinteger("Reminder", "Enter Day (1-31):", minvalue=1, maxvalue=31)
        note = simpledialog.askstring("Reminder", "Enter Reminder Note:")
        if day and note:
            date_key = f"{year_var.get()}-{month_var.get()}-{day}"
            if date_key not in reminders:
                reminders[date_key] = []
            reminders[date_key].append(note)
            messagebox.showinfo("Reminder Set", f"Reminder for {date_key} added!")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def delete_reminder():
    date = simpledialog.askstring("Delete", "Enter date (YYYY-M-D):")
    if date and date in reminders:
        reminders.pop(date)
        messagebox.showinfo("Deleted", f"All reminders for {date} deleted.")
    else:
        messagebox.showinfo("Not Found", "No reminder found for that date.")

def show_reminder_by_date():
    date = simpledialog.askstring("Check Reminder", "Enter date (YYYY-M-D):")
    if date:
        notes = reminders.get(date)
        if notes:
            note_text = "\n• ".join(notes)
            messagebox.showinfo(f"Reminders on {date}", f"• {note_text}")
        else:
            messagebox.showinfo("No Reminder", f"No reminder set for {date}.")

def show_today_reminder():
    today = datetime.today()
    key = f"{today.year}-{today.month}-{today.day}"
    notes = reminders.get(key)
    if notes:
        note_text = "\n• ".join(notes)
        messagebox.showinfo("Today's Reminder", f"• {note_text}")
    else:
        messagebox.showinfo("No Reminder", "No reminder set for today.")

# ---------------- GUI Setup ---------------- #
root = tk.Tk()
root.title("📅 Calendar & Reminder App")
root.geometry("580x680")
root.configure(bg="#eaf2f8")

# Fonts
TITLE_FONT = ("Segoe UI", 24, "bold")
LABEL_FONT = ("Segoe UI", 12)
TEXT_FONT = ("Consolas", 13)

# ---------------- Title ---------------- #
tk.Label(root, text="📅 Calendar & Reminder App", font=TITLE_FONT, bg="#eaf2f8", fg="#2c3e50").pack(pady=20)

# ---------------- Input Section ---------------- #
input_frame = tk.Frame(root, bg="#eaf2f8")
input_frame.pack(pady=10)

tk.Label(input_frame, text="Month:", font=LABEL_FONT, bg="#eaf2f8").grid(row=0, column=0, padx=10)
month_var = tk.StringVar(value=str(datetime.now().month))
tk.Entry(input_frame, textvariable=month_var, width=5, font=LABEL_FONT, justify='center').grid(row=0, column=1)

tk.Label(input_frame, text="Year:", font=LABEL_FONT, bg="#eaf2f8").grid(row=0, column=2, padx=10)
year_var = tk.StringVar(value=str(datetime.now().year))
tk.Entry(input_frame, textvariable=year_var, width=8, font=LABEL_FONT, justify='center').grid(row=0, column=3)

# ---------------- Calendar Display ---------------- #
cal_output = tk.Text(root, width=60, height=10, font=TEXT_FONT, bg="#fbfcfc", bd=0, padx=10, pady=10, wrap='none')
cal_output.pack(pady=10)

# ---------------- Buttons ---------------- #
btn_frame = tk.Frame(root, bg="#eaf2f8")
btn_frame.pack(pady=20)

def styled_button(master, text, command, bg, fg, width):
    return tk.Button(master, text=text, command=command, font=("Segoe UI", 11, "bold"),
                     bg=bg, fg=fg, activebackground=bg, activeforeground=fg,
                     bd=0, padx=10, pady=5, width=width, relief="flat", cursor="hand2")

styled_button(btn_frame, "📆 Show Calendar", show_calendar, "#1abc9c", "white", 25).grid(row=0, column=0, padx=10, pady=10)
styled_button(btn_frame, "📝 Set Reminder", set_reminder, "#3498db", "white", 25).grid(row=1, column=0, padx=10, pady=10)
styled_button(btn_frame, "📌 Show Today's Reminder", show_today_reminder, "#f39c12", "white", 25).grid(row=2, column=0, padx=10, pady=10)
styled_button(btn_frame, "📅 View by Date", show_reminder_by_date, "#8e44ad", "white", 25).grid(row=3, column=0, padx=10, pady=10)
styled_button(btn_frame, "❌ Delete Reminder", delete_reminder, "#e74c3c", "white", 25).grid(row=4, column=0, padx=10, pady=10)

# ---------------- Footer ---------------- #
tk.Label(root, text="© 2025 Chaitanya", bg="#eaf2f8", fg="#7f8c8d", font=("Segoe UI", 10)).pack(side="bottom", pady=10)

root.mainloop()
