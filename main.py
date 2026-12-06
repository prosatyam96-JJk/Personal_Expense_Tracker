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


# Sidebar section

sidebar = ctk.CTkFrame(
    app,
    width=200,
    height=600
)

sidebar.pack(side="left", fill="y")

#Sidebar Heading

sidebar_heading = ctk.CTkLabel(
    sidebar,
    text="EXPENSE TRACKER",
    font=("Arial", 18, "bold")
)

sidebar_heading.pack(pady=30)


#Show Dashboard command 

def show_dashboard_message():
    print("Dashboard Button clicked!")

#Hiding Pages

def hide_all_pages():
    dashboard_page.pack_forget()
    add_expense_page.pack_forget()                  #pack.forget() hides the pages
    history_page.pack_forget()                      #pack() display that page again

#Dashboard function
def show_dashboard():
    hide_all_pages()
    dashboard_page.pack(fill="both", expand=True)       #Page Switcing Functions

def show_add_expense():
    hide_all_pages()
    add_expense_page.pack(fill="both", expand=True)

def show_transaction_history():
    hide_all_pages()
    history_page.pack(fill="both", expand=True)


# Dashboard navigation button

dashboard_btn = ctk.CTkButton(
    sidebar,
    text="Dashboard",
    command=show_dashboard
)

dashboard_btn.pack(pady=10, padx=15)

#Add expense Command 

#def add_expense():
   # print("Expense added")


#sidebar Expense button

add_expense_btn = ctk.CTkButton(
    sidebar,
    text="Add Expense",
    command=show_add_expense
)

add_expense_btn.pack(pady=10, padx=15)

#Transaction History command

# def show_history():
#     print("Transaction History")

#Transaction History Button

transaction_history = ctk.CTkButton(
    sidebar,
    text="Transaction History",
    command=show_transaction_history
)

transaction_history.pack(pady=10, padx=15)

#Content Section

content = ctk.CTkFrame(
    app,
    height=600,
    width=800
)

content.pack(side="right", fill="both", expand=True)

#three pages inside the content frame for page navigation

dashboard_page = ctk.CTkFrame(content)
add_expense_page = ctk.CTkFrame(content)
history_page = ctk.CTkFrame(content)

dashboard_page.pack(fill="both", expand=True)

#Window Application Heading

heading = ctk.CTkLabel(
    dashboard_page,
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
    dashboard_page,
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

frame_heading.pack(pady=20)



# ==========================================
# START APPLICATION
# ==========================================

#Event Loop

app.mainloop()