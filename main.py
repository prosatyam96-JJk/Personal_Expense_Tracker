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

# ==========================================
# MAIN FRAME
# ==========================================

# Create a frame inside the main application window.
# This frame will act as a container for other widgets.

main_frame = ctk.CTkFrame(
    app,
    width=800,
    height=400,
)

# Display the frame inside the application window.
# padx adds horizontal spacing.
# pady adds vertical spacing.

main_frame.pack(padx=20, pady=20)


# ==========================================
# FRAME HEADING
# ==========================================

# Create a label whose parent is main_frame.
# This means the label belongs inside the frame.

frame_heading = ctk.CTkLabel(
    main_frame,
    text="Dashboard",
    font=("Arial", 22, "bold")
)

# Display the label inside main_frame.

frame_heading.pack(pady=30)


# ==========================================
# START APPLICATION
# ==========================================

#Event Loop

app.mainloop()