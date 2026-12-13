# ==========================================
# PERSONAL EXPENSE TRACKER
# Main Application File
# ==========================================

# Import CustomTkinter library

import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
from datetime import datetime
from tkinter import ttk

#Expense List

Expense = []

income = []

transaction = []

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



#Currency Formating

def format_currency(amount):
    amount = f"{amount:.2f}"

    integer_part, decimal_part = amount.split(".")

    if len(integer_part) > 3:
        last_three = integer_part[-3:]
        remaining = integer_part[:-3]

        remaining = ",".join(
            [remaining[max(i-2, 0):i] for i in range(len(remaining), 0, -2)][::-1]
        )

        integer_part = remaining + "," + last_three

    return f"₹{integer_part}.{decimal_part}"

#Hiding Pages

def hide_all_pages():
    dashboard_page.pack_forget()
    add_expense_page.pack_forget()                  #pack.forget() hides the pages
    history_page.pack_forget()                      #pack() display that page again
    add_income_page.pack_forget()
#Dashboard function
def show_dashboard():
    hide_all_pages()
    dashboard_page.pack(fill="both", expand=True)       #Page Switcing Functions

def show_add_expense():
    hide_all_pages()
    add_expense_page.pack(fill="both", expand=True)


def show_income():
    hide_all_pages()
    add_income_page.pack(fill="both", expand=True)




def show_transaction_history():
    hide_all_pages()

    # Remove previously displayed rows
    for row in history_table.get_children():
        history_table.delete(row)

    # Display all transactions
    for item in transaction:
        history_table.insert(
            "",
            "end",
            values=(
                item["date"],
                item["type"],
                format_currency(item['amount'])
            )
        )

    history_page.pack(fill="both", expand=True)


#Sidebar Buttons


# Dashboard navigation button(sidebar)

dashboard_btn = ctk.CTkButton(
    sidebar,
    text="Dashboard",
    command=show_dashboard,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
)

dashboard_btn.pack(pady=10, padx=15)


#sidebar Expense button

add_expense_btn = ctk.CTkButton(
    sidebar,
    text="Add Expense",
    command=show_add_expense,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
)

add_expense_btn.pack(pady=10, padx=15)

#Income Button

add_income_btn = ctk.CTkButton(
    sidebar,
    text="Add Income",
    command=show_income,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
)

add_income_btn.pack(pady=10, padx=15)


#Transaction History Button

transaction_history = ctk.CTkButton(
    sidebar,
    text="Transaction History",
    command=show_transaction_history,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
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
dashboard_page.pack(fill="both", expand=True)

#Expense Page
add_expense_page = ctk.CTkFrame(content)

#Expense Page Heading
expense_page_heading = ctk.CTkLabel(
    add_expense_page,
    text="Add new Expense",
    font=("Arial", 28, "bold")
)

expense_page_heading.pack(pady=30)

#Amount label

amount_label= ctk.CTkLabel(
    add_expense_page,
    text="Amount (₹)",
    font=("Arial", 16, "bold")
)

amount_label.pack(pady=10)

#Amount entry

amount_entry=ctk.CTkEntry(
    add_expense_page,
    placeholder_text="Enter Expense Amount",
    width=300
)

amount_entry.pack(pady=10)





#Add income function
def add_income():
    raw_amount = income_amount_entry.get().strip()

    if not raw_amount:
        CTkMessagebox(
            title="Warning",
            message="Please Enter Income Amount.",
            icon="warning"
        )
        return
    try:
        amount = float(income_amount_entry.get())

        if amount <= 0:
            CTkMessagebox(
                title="Invalid Amount",
                message="Amount must be greater than Zero!",
                icon="Warning"
            )
            return
        income.append(amount)

        transaction.append({
            "type": "Income",
            "amount": amount,
            "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })
        
        total_income = sum(income)
        income_amount.configure(text=f"₹{total_income:,.2f}")

        CTkMessagebox(
            title="Success",
            message=f"Income amount ₹{amount} added successfully!",
            icon="check"
        )

        income_amount_entry.delete(0, "end")

    except ValueError:
        CTkMessagebox(
            title="Invalid Input",
            message="Please enter a valid numeric amount!",
            icon="cancel"
        )
        

#Income page heading
add_income_page = ctk.CTkFrame(content)

income_page_heading = ctk.CTkLabel(
    add_income_page,
    text="Add New Income",
    font=("Arial", 28, "bold")

)
income_page_heading.pack(pady=30)

#Income Amount Label

income_amount_label = ctk.CTkLabel(
    add_income_page,
    text="Amount (₹)",
    font=("Arial", 16, "bold")
)

income_amount_label.pack(pady=10)

#Income Amount Entry

income_amount_entry = ctk.CTkEntry(
    add_income_page,
    placeholder_text="Enter Income Amount",
    width=300
)

income_amount_entry.pack(pady=10)

#Income Amount Button

Income_btn = ctk.CTkButton(
    add_income_page,
    text="Add Income",
    width=200,
    command=add_income
)

Income_btn.pack(pady=20)





# Function to add an expense
# Read amount entered by the user

def add_expense():

    raw_amount = amount_entry.get().strip()

    if not raw_amount:
        CTkMessagebox(
            title="Warning",
            message="Please enter an expense amount.",
            icon="warning"

        )
        return
    try:
        amount = float(amount_entry.get())

        if amount <= 0:
            CTkMessagebox(
                title="Invalid Amount",
                message="Amount must be greater than zero!",
                icon="warning"
            )
            
            return
        Expense.append(amount)

        transaction.append({
            "type": "Expense",
            "amount": amount,
            "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })
        
        print("All expenses:", Expense)
        total_expense = sum(Expense)
        total_income = sum(income)
        balance = total_income - total_expense

        expense_amount.configure(text=f"₹{total_expense:,.2f}")

        balance_amount.configure(text=f"₹{balance:,.2f}")


        print("Total Expense:", total_expense)

        CTkMessagebox(
            title="Success",
            message=f"Expense amount ₹{amount} accepted!",
            icon="check"
        )
        amount_entry.delete(0, "end")
    
        

    except ValueError:
        CTkMessagebox(
            title="Invalid Input",
            message="Please enter a valid numeric amount!",
            icon="cancel"

        )


# Add Expense button
add_Expense_btn = ctk.CTkButton(
    add_expense_page,
    text="Add Expense",
    width=200,
    command=add_expense
)

add_Expense_btn.pack(pady=20)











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
    height=100,
)

# Display the frame inside the application window.
# padx adds horizontal spacing.
# pady adds vertical spacing.

main_frame.pack(fill="both", expand=True, padx=20, pady=5)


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

frame_heading.pack(pady=10)

# Income summary card

Income_card = ctk.CTkFrame(
    main_frame,
    width=220,
    height=120,
    fg_color="#1E293B",
    
)

Income_card.pack(side="left", anchor="nw", padx=15, pady=10)

# Income card title

income_title = ctk.CTkLabel(
    Income_card,
    text="Total Income",
    font=("Arial", 18, "bold")
)

income_title.pack(pady=15)

#Income Amount

income_amount = ctk.CTkLabel(
    Income_card,
    text="₹0",
    font=("Arial", 24, "bold"),
    text_color="#2ECC71"
)

income_amount.pack(pady=10)

# Expense summary card

expense_card = ctk.CTkFrame(
    main_frame,
    width=220,
    height=120
)

expense_card.pack(side="left", anchor="nw", padx=190, pady=10)

# Expense card title

expense_card_title = ctk.CTkLabel(
    expense_card,
    text="Total Expense",
    font=("Arial", 18, "bold")
)

expense_card_title.pack(pady=15)

# Expense amount

expense_amount= ctk.CTkLabel(
    expense_card,
    text="₹0",
    font=("Arial", 24, "bold"),
    text_color="#E74C3C"
)

expense_amount.pack(pady=10)

# Balance summary card

balance_card= ctk.CTkFrame(
    main_frame,
    width=220,
    height=120
)

balance_card.pack(
    side="left",
    anchor="nw",
    pady=10,
    padx=15
)

# Balance card title

balance_card_title = ctk.CTkLabel(
    balance_card,
    text="Avl. Balance",
    font=("Arial", 18, "bold")
)

balance_card_title.pack(pady=15)

#balance amount

balance_amount= ctk.CTkLabel(
    balance_card,
    text="₹0",
    font=("Arial", 24, "bold"),
    text_color="#3498DB"
)

balance_amount.pack(pady=10)

#Financial Calculation

total_income = sum(income)
total_expense = sum(Expense)

balance= total_income - total_expense

income_amount.configure(text=format_currency(total_income))
expense_amount.configure(text=format_currency(total_expense))
balance_amount.configure(text=format_currency(balance))

# ==========================================
#History page and Heading
history_page = ctk.CTkFrame(content)

history_page_heading = ctk.CTkLabel(
    history_page,
    text="Transaction History",
    font=("Arial", 28, "bold")
)
history_page_heading.pack(pady=30)

# History page table

history_table = ttk.Treeview(
    history_page,
    columns=("date", "type", "amount"),
    show="headings"
)

#Column Heading
history_table.heading("date", text="Date & Time")
history_table.heading("type", text="Transaction Type")
history_table.heading("amount", text="Amount (₹)")

#Configure column width

history_table.column("date", width=180, anchor="center")
history_table.column("type", width=180, anchor="center")
history_table.column("amount", width=150, anchor="center")

#Table Display

history_table.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)


# START APPLICATION
# ==========================================

#Event Loop

app.mainloop()