# ==========================================
# PERSONAL EXPENSE TRACKER
# Main Application File
# ==========================================

# Import CustomTkinter library

import customtkinter as ctk

#Configuring Application appearence

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

#Main Window Application

app = ctk.CTk()

#Configuring Window Properties

app.title("Personal Expense Tracker")
app.geometry("1000x650")

#Window Application Heading

heading = ctk.CTkLabel(
    app,
    text="Personal Expense Tracker",
    font=("Arial", 28, "bold")
)

#Display Heading using pack geometry

heading.pack(pady=30)

#Event Loop

app.mainloop()